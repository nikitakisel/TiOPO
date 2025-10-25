import pytest
from pathlib import Path
from typing import Any, Iterable, Mapping, List, Dict
from graph import Graph, Reader, Writer, GraphReaderWriterHtml, GraphReaderWriterTxt

HTML_LINE_CONNECTED = """<html><head></head><body>
<h2>1 2</h2>
<h2>2 4</h2>
<h2>4 3</h2>
<h2>3 1</h2>
</body></html>
"""

HTML_LINE_IS_NOT_CONNECTED = """<html><head></head><body>
<h2>2 4</h2>
<h2>4 3</h2>
</body></html>
"""

TXT_MATRIX_CONNECTED = """1 2
2 4
4 3
3 1
"""

EXPECTED_ADJACENCY_MATRIX_CONNECTED = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]

EXPECTED_HTML_ADJACENCY_MATRIX_CONNECTED = (
    "<html><head></head><body>\n"
    "<h2>0 1 1 0</h2>\n"
    "<h2>1 0 0 1</h2>\n"
    "<h2>1 0 0 1</h2>\n"
    "<h2>0 1 1 0</h2>\n"
    "</body></html>\n"
)

EXPECTED_TXT_ADJACENCY_MATRIX_CONNECTED = (
    " 0  1  1  0\n"
    " 1  0  0  1\n"
    " 1  0  0  1\n"
    " 0  1  1  0\n"
)

EXPECTED_ADJACENCY_LIST_CONNECTED: Dict[int, List[int]] = {
    1: [2, 3],
    2: [1, 4],
    3: [4, 1],
    4: [2, 3]
}


class FluentAssert:
    def __init__(self, actual: Any):
        self.actual = actual
        self._msg = None

    def described_as(self, msg: str):
        self._msg = msg
        return self

    def _fail(self, default: str):
        raise AssertionError(self._msg or default)

    def is_not_none(self):
        if self.actual is None:
            self._fail("Expected value to be not None")
        return self

    def is_not_empty(self):
        if self.actual is None:
            self._fail("Expected not empty, actual is None")
        try:
            length = len(self.actual)  # type: ignore
        except Exception:
            self._fail("Object has no length, cannot assert not empty")
        if length == 0:
            self._fail("Expected not empty")
        return self

    def is_equal_to(self, expected: Any):
        if self.actual != expected:
            self._fail(f"Expected {expected!r}, got {self.actual!r}")
        return self

    def is_deep_equal_to(self, expected: Any):
        return self.is_equal_to(expected)

    def has_size(self, expected_size: int):
        try:
            length = len(self.actual)  # type: ignore
        except Exception:
            self._fail("Object has no length, cannot assert size")
        if length != expected_size:
            self._fail(f"Expected size {expected_size}, got {length}")
        return self

    def is_true(self):
        if self.actual is not True:
            self._fail("Expected True")
        return self

    def is_false(self):
        if self.actual is not False:
            self._fail("Expected False")
        return self


def assert_that(value: Any) -> FluentAssert:
    return FluentAssert(value)


@pytest.fixture
def tmp_file_factory(tmp_path):
    def _create(content: str, suffix: str = ".txt") -> Path:
        p = tmp_path / ("tmp_" + str(len(list(tmp_path.iterdir()))) + suffix)
        p.write_text(content, encoding="utf-8")
        return p
    return _create


def _read_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _is_graph_connected(graph: Graph) -> bool:
    if graph._incidence_matrix is None:
        return False
    num_vertices = len(graph._incidence_matrix)
    if num_vertices == 0:
        return False
    start = 1
    for v in range(1, num_vertices + 1):
        if graph.shortest_path(start, v) is None:
            return False
    return True


def _adjacency_from_incidence(graph: Graph):
    assert graph._incidence_matrix is not None
    return graph._convert_incidence_matrix_to_adjacency_matrix(graph._incidence_matrix)


class TestGraphWithFluentAssert:
    def test_read_graph(self, tmp_file_factory):
        file_path = tmp_file_factory(HTML_LINE_CONNECTED, suffix=".html")
        reader = Reader(str(file_path))
        graph = Graph(graph_reader=GraphReaderWriterHtml(), graph_writer=GraphReaderWriterTxt())
        graph.read_from_file(reader)

        assert_that(graph._incidence_matrix)\
            .described_as("Считанная матрица равна null!")\
            .is_not_none()
        assert_that(graph._incidence_matrix)\
            .described_as("Считанная матрица пуста!")\
            .is_not_empty()
        adjacency = _adjacency_from_incidence(graph)
        assert_that(adjacency)\
            .described_as("Считанная матрица не равна ожидаемому массиву!")\
            .is_deep_equal_to(EXPECTED_ADJACENCY_MATRIX_CONNECTED)

    def test_write_graph(self, tmp_file_factory):
        file_path_in = tmp_file_factory(HTML_LINE_CONNECTED, suffix=".html")
        file_path_out = tmp_file_factory("", suffix=".txt")
        reader = Reader(str(file_path_in))
        writer = Writer(str(file_path_out))
        graph = Graph(graph_reader=GraphReaderWriterHtml(), graph_writer=GraphReaderWriterTxt())
        graph.read_from_file(reader)
        graph.write_to_file(writer)

        written = _read_file(file_path_out)
        assert_that(written)\
            .described_as("Записанная строка пуста!")\
            .is_not_empty()
        assert_that(written)\
            .described_as("Записанная строка не равна ожидаемой матрице!")\
            .is_equal_to(EXPECTED_TXT_ADJACENCY_MATRIX_CONNECTED)

    def test_graph_reader_html_direct(self, tmp_file_factory):
        file_path = tmp_file_factory(HTML_LINE_CONNECTED, suffix=".html")
        reader = Reader(str(file_path))
        adjacency_list = GraphReaderWriterHtml().load_adjacency_list(reader)

        assert_that(adjacency_list)\
            .described_as("Считанный список равен null!")\
            .is_not_none()
        assert_that(adjacency_list)\
            .described_as("Считанный список пуст!")\
            .is_not_empty()
        assert_that(len(adjacency_list))\
            .described_as("Размер считанного списка не равен ожидаемому!")\
            .is_equal_to(4)

        # normalize for comparison: sort neighbor lists
        for k, v in adjacency_list.items():
            adjacency_list[k] = sorted(v)
        for k, v in EXPECTED_ADJACENCY_LIST_CONNECTED.items():
            assert_that(adjacency_list[k])\
                .described_as(f"Считанный список не равен ожидаемому списку для вершины {k}!")\
                .is_equal_to(sorted(v))

    def test_write_graph_html_direct(self, tmp_file_factory):
        file_path_out = tmp_file_factory("", suffix=".html")
        writer = Writer(str(file_path_out))
        GraphReaderWriterHtml().save_adjacency_matrix(writer, EXPECTED_ADJACENCY_MATRIX_CONNECTED)
        writer.finalize()
        written = _read_file(file_path_out)
        assert_that(written).described_as("Записанная матрица пуста!").is_not_empty()
        assert_that(written)\
            .described_as("Записанная матрица не совпадает с ожидаемой!")\
            .is_equal_to(EXPECTED_HTML_ADJACENCY_MATRIX_CONNECTED)

    def test_graph_reader_txt_direct(self, tmp_file_factory):
        file_path = tmp_file_factory(TXT_MATRIX_CONNECTED, suffix=".txt")
        reader = Reader(str(file_path))
        adjacency_list = GraphReaderWriterTxt().load_adjacency_list(reader)

        assert_that(adjacency_list)\
            .described_as("Считанный список равен null!")\
            .is_not_none()
        assert_that(adjacency_list)\
            .described_as("Считанный список пуст!")\
            .is_not_empty()
        assert_that(len(adjacency_list))\
            .described_as("Размер считанного списка не равен ожидаемому!")\
            .is_equal_to(4)

        for k, v in adjacency_list.items():
            adjacency_list[k] = sorted(v)
        for k, v in EXPECTED_ADJACENCY_LIST_CONNECTED.items():
            assert_that(adjacency_list[k]).described_as(f"Считанный список не равен ожидаемому списку для вершины {k}!").is_equal_to(sorted(v))

    def test_write_graph_txt_direct(self, tmp_file_factory):
        file_path_out = tmp_file_factory("", suffix=".txt")
        writer = Writer(str(file_path_out))
        GraphReaderWriterTxt().save_adjacency_matrix(writer, EXPECTED_ADJACENCY_MATRIX_CONNECTED)
        writer.finalize()
        written = _read_file(file_path_out)
        assert_that(written)\
            .described_as("Записанная матрица пуста!")\
            .is_not_empty()
        assert_that(written)\
            .described_as("Записанная матрица не совпадает с ожидаемой!")\
            .is_equal_to(EXPECTED_TXT_ADJACENCY_MATRIX_CONNECTED)

    def test_is_connected(self, tmp_file_factory):
        file_path = tmp_file_factory(HTML_LINE_CONNECTED, suffix=".html")
        reader = Reader(str(file_path))
        graph = Graph(graph_reader=GraphReaderWriterHtml(), graph_writer=GraphReaderWriterTxt())
        graph.read_from_file(reader)
        assert_that(_is_graph_connected(graph))\
            .described_as("Граф не связный, ожидалось обратное!")\
            .is_true()

    def test_is_not_connected(self, tmp_file_factory):
        file_path = tmp_file_factory(HTML_LINE_IS_NOT_CONNECTED, suffix=".html")
        reader = Reader(str(file_path))
        graph = Graph(graph_reader=GraphReaderWriterHtml(), graph_writer=GraphReaderWriterTxt())
        graph.read_from_file(reader)
        assert_that(_is_graph_connected(graph))\
            .described_as("Граф связный, ожидалось обратное!")\
            .is_false()
