# import pytest
# from io import StringIO
# from graph import Graph, GraphReaderWriterHtml, GraphReaderWriterTxt, Reader, Writer, Edge
#
#
# class MockReader(Reader):
#     def __init__(self, content: str):
#         self._lines = [line.strip() for line in content.splitlines() if line.strip()]
#         self._current_line_index = 0
#
#     def prepare_to_read(self) -> None:
#         self._current_line_index = 0
#
#     def read_line(self):
#         if self._current_line_index >= len(self._lines):
#             return None
#         line = self._lines[self._current_line_index]
#         self._current_line_index += 1
#         return line
#
#
# class MockWriter(Writer):
#     def __init__(self):
#         self._buffer = []
#
#     def write(self, s: str) -> None:
#         self._buffer.append(s)
#
#     def finalize(self) -> None:
#         pass
#
#     def getvalue(self) -> str:
#         return "".join(self._buffer)
#
#
# htmlLineConnected = (
#     "<html><head></head><body>\n"
#     "<h2>1 2</h2>\n"
#     "<h2>2 4</h2>\n"
#     "<h2>4 3</h2>\n"
#     "<h2>3 1</h2>\n"
#     "</body></html>\n"
# )
#
# htmlLineIsNotConnected = (
#     "<html><head></head><body>\n"
#     "<h2>1 2</h2>\n"
#     "<h2>3 4</h2>\n"
#     "</body></html>\n"
# )
#
# txtEdgesConnected = (
#     "1 2\n"
#     "2 4\n"
#     "4 3\n"
#     "3 1\n"
# )
#
# txtEdgesConnectedSecond = "1 2\n"
#
# arrayFromFileConnected = [
#     [1, 1, 0, 0],
#     [1, 0, 1, 0],
#     [0, 1, 0, 1],
#     [0, 0, 1, 1],
# ]
#
# arrayFromFileConnectedSecond = [
#     [1],
#     [1],
# ]
#
# adjacencyMatrixConnected = [
#     [0, 1, 1, 0],
#     [1, 0, 0, 1],
#     [1, 0, 0, 1],
#     [0, 1, 1, 0],
# ]
#
# htmlLineConnectedMatrixConnected = (
#     "<html><head></head><body>\n"
#     "<h2>0 1 1 0</h2>\n"
#     "<h2>1 0 0 1</h2>\n"
#     "<h2>1 0 0 1</h2>\n"
#     "<h2>0 1 1 0</h2>\n"
#     "</body></html>\n"
# )
#
# txtLineMatrixConnected = (
#     " 0  1  1  0\n"
#     " 1  0  0  1\n"
#     " 1  0  0  1\n"
#     " 0  1  1  0\n"
# )
#
# listFromFileConnected_edges = [
#     Edge(1, 2),
#     Edge(2, 4),
#     Edge(4, 3),
#     Edge(3, 1),
# ]
#
#
# class TestAssertJGraph:
#     def test_read_graph(self):
#         reader = MockReader(htmlLineConnected)
#         graph = Graph(GraphReaderWriterHtml(), GraphReaderWriterTxt())
#         graph.read_from_file(reader)
#         assert graph._incidence_matrix is not None
#         assert graph._incidence_matrix != []
#         assert graph._incidence_matrix == arrayFromFileConnected
#
#     def test_write_graph(self):
#         reader = MockReader(htmlLineConnected)
#         graph = Graph(GraphReaderWriterHtml(), GraphReaderWriterTxt())
#         graph.read_from_file(reader)
#         writer = MockWriter()
#         graph.write_to_file(writer)
#         out = writer.getvalue()
#         assert out != ""
#         assert out == txtLineMatrixConnected
#
#     def test_graphReader_html(self):
#         reader = MockReader(htmlLineConnected)
#         adjacency_list = GraphReaderWriterHtml().load_adjacency_list(reader)
#         assert adjacency_list is not None
#         assert adjacency_list != {}
#         expected = {1: [2, 3], 2: [1, 4], 4: [2, 3], 3: [4, 1]}
#         assert expected == adjacency_list
#
#     def test_write_graph_html(self):
#         writer = MockWriter()
#         GraphReaderWriterHtml().save_adjacency_matrix(writer, adjacencyMatrixConnected)
#         out = writer.getvalue()
#         assert out != ""
#         assert out == htmlLineConnectedMatrixConnected
#
#     def test_graphReader_txt(self):
#         reader = MockReader(txtEdgesConnected)
#         adjacency_list = GraphReaderWriterTxt().load_adjacency_list(reader)
#         assert adjacency_list is not None
#         assert adjacency_list != {}
#         expected = {1: [2, 3], 2: [1, 4], 4: [2, 3], 3: [4, 1]}
#         assert expected == adjacency_list
#
#     def test_write_graph_txt(self):
#         writer = MockWriter()
#         GraphReaderWriterTxt().save_adjacency_matrix(writer, adjacencyMatrixConnected)
#         out = writer.getvalue()
#         assert out != ""
#         assert out == txtLineMatrixConnected
#
#     def test_is_connected(self):
#         reader = MockReader(htmlLineConnected)
#         graph = Graph(GraphReaderWriterHtml(), GraphReaderWriterTxt())
#         graph.read_from_file(reader)
#         path = graph.shortest_path(1, 4)
#         assert path is not None
#         second_reader = MockReader(txtEdgesConnectedSecond)
#         second_graph = Graph(GraphReaderWriterTxt(), GraphReaderWriterTxt())
#         second_graph.read_from_file(second_reader)
#         path2 = second_graph.shortest_path(1, 2)
#         assert path2 is not None
#
#     def test_is_not_connected(self):
#         reader = MockReader(htmlLineIsNotConnected)
#         graph = Graph(GraphReaderWriterHtml(), GraphReaderWriterTxt())
#         graph.read_from_file(reader)
#         path = graph.shortest_path(1, 4)
#         assert path is None
#
#     def test_edge_repr_and_equality_like(self):
#         e1 = Edge(1, 2)
#         e2 = Edge(1, 2)
#         e3 = Edge(2, 1)
#         assert e1.from_node == e2.from_node
#         assert e1.to_node == e2.to_node
#         assert (e1.from_node, e1.to_node) != (e3.from_node, e3.to_node)
#         assert "from=1" in repr(e1)
#         assert "to=2" in repr(e1)
#         assert not (e1 is None)


import pytest
import uuid
from pathlib import Path
from graph import *


HTML_LINE_CONNECTED = """
<html><head></head><body>
<h2>1 2</h2>
<h2>2 4</h2>
<h2>4 3</h2>
<h2>3 1</h2>
</body></html>
"""
TXT_LINE_DISCONNECTED = """
1 2
3 4
"""
TXT_LINE_CONNECTED = """
1 2
2 4
4 3
3 1
"""
EXPECTED_ADJACENCY_MATRIX_CONNECTED = [
    [0, 1, 1, 0],  # Vertex 1 (index 0)
    [1, 0, 0, 1],  # Vertex 2 (index 1)
    [1, 0, 0, 1],  # Vertex 3 (index 2)
    [0, 1, 1, 0]  # Vertex 4 (index 3)
]

# Expected HTML output - Adjusted to match implementation (single newline at end)
EXPECTED_HTML_ADJACENCY_MATRIX_CONNECTED = """<html><head></head><body>
<h2>0 1 1 0</h2>
<h2>1 0 0 1</h2>
<h2>1 0 0 1</h2>
<h2>0 1 1 0</h2>
</body></html>
"""
# Expected TXT output - Adjusted to match implementation (formatted with " 0", " 1", and single newline per row, NO extra final newline)
EXPECTED_TXT_ADJACENCY_MATRIX_CONNECTED = """ 0  1  1  0
 1  0  0  1
 1  0  0  1
 0  1  1  0
"""
EXPECTED_ADJACENCY_LIST_CONNECTED = {
    1: [2, 3],
    2: [1, 4],
    4: [2, 3],
    3: [4, 1]
}


@pytest.fixture
def create_temp_file(tmp_path):
    """
    A pytest fixture that provides a function to create a temporary file
    and automatically cleans it up.
    `tmp_path` is a built-in pytest fixture.
    """

    def _creator(content: str, file_extension: str = "txt") -> str:
        file_path = tmp_path / f"{uuid.uuid4()}.{file_extension}"
        file_path.write_text(content, encoding="utf-8")
        return str(file_path)

    return _creator


class TestGraphOperations:
    """
    Using a class for grouping tests, similar to unittest.TestCase,
    but without inheriting from it.
    """

    def test_read_graph_html(self, create_temp_file):
        file_path = create_temp_file(HTML_LINE_CONNECTED, file_extension="html")
        reader = Reader(file_path)
        graph_reader_writer = GraphReaderWriterHtml()
        graph = Graph(graph_reader=graph_reader_writer, graph_writer=graph_reader_writer)

        graph.read_from_file(reader)

        assert graph._incidence_matrix is not None, "Incidence matrix should not be None after reading"
        adjacency_matrix = graph._convert_incidence_matrix_to_adjacency_matrix(graph._incidence_matrix)
        assert adjacency_matrix == EXPECTED_ADJACENCY_MATRIX_CONNECTED, "Error reading graph from HTML"

    def test_read_graph_txt(self, create_temp_file):
        file_path = create_temp_file(TXT_LINE_CONNECTED)
        reader = Reader(file_path)
        graph_reader_writer = GraphReaderWriterTxt()
        graph = Graph(graph_reader=graph_reader_writer, graph_writer=graph_reader_writer)

        graph.read_from_file(reader)

        assert graph._incidence_matrix is not None, "Incidence matrix should not be None after reading"
        adjacency_matrix = graph._convert_incidence_matrix_to_adjacency_matrix(graph._incidence_matrix)
        assert adjacency_matrix == EXPECTED_ADJACENCY_MATRIX_CONNECTED, "Error reading graph from TXT"

    # MARK: - Запись графа в файл

    def test_write_graph_html(self, create_temp_file):
        file_path_read = create_temp_file(HTML_LINE_CONNECTED, file_extension="html")
        reader = Reader(file_path_read)
        graph_reader_writer = GraphReaderWriterHtml()
        graph = Graph(graph_reader=graph_reader_writer, graph_writer=graph_reader_writer)

        graph.read_from_file(reader)

        file_path_write = create_temp_file("", file_extension="html")
        writer = Writer(file_path_write)

        graph.write_to_file(writer)

        written_content = Path(file_path_write).read_text(encoding="utf-8")
        assert written_content == EXPECTED_HTML_ADJACENCY_MATRIX_CONNECTED, "Error writing graph to HTML"

    def test_write_graph_txt(self, create_temp_file):
        file_path_read = create_temp_file(TXT_LINE_CONNECTED)
        reader = Reader(file_path_read)
        graph_reader_writer = GraphReaderWriterTxt()
        graph = Graph(graph_reader=graph_reader_writer, graph_writer=graph_reader_writer)

        graph.read_from_file(reader)

        file_path_write = create_temp_file("")
        writer = Writer(file_path_write)

        graph.write_to_file(writer)

        written_content = Path(file_path_write).read_text(encoding="utf-8")
        assert written_content == EXPECTED_TXT_ADJACENCY_MATRIX_CONNECTED, "Error writing graph to TXT"

    # MARK: - Тесты Reader/Writer по отдельности (Indirectly via GraphReaderWriter)

    def test_graph_reader_html_direct(self, create_temp_file):
        file_path = create_temp_file(HTML_LINE_CONNECTED, file_extension="html")
        reader = Reader(file_path)
        adjacency_list = GraphReaderWriterHtml().load_adjacency_list(reader)

        assert len(adjacency_list) == len(EXPECTED_ADJACENCY_LIST_CONNECTED)
        for vertex, neighbors in adjacency_list.items():
            assert sorted(neighbors) == sorted(
                EXPECTED_ADJACENCY_LIST_CONNECTED[vertex]), f"Incorrect neighbors for vertex {vertex}"

    def test_graph_reader_txt_direct(self, create_temp_file):
        file_path = create_temp_file(TXT_LINE_CONNECTED)
        reader = Reader(file_path)
        adjacency_list = GraphReaderWriterTxt().load_adjacency_list(reader)

        assert len(adjacency_list) == len(EXPECTED_ADJACENCY_LIST_CONNECTED)
        for vertex, neighbors in adjacency_list.items():
            assert sorted(neighbors) == sorted(
                EXPECTED_ADJACENCY_LIST_CONNECTED[vertex]), f"Incorrect neighbors for vertex {vertex}"

    # MARK: - Тесты алгоритма поиска кратчайшего пути

    def test_shortest_path_exists(self, create_temp_file):
        file_path = create_temp_file(TXT_LINE_CONNECTED)
        reader = Reader(file_path)
        graph_reader_writer = GraphReaderWriterTxt()
        graph = Graph(graph_reader=graph_reader_writer, graph_writer=graph_reader_writer)

        graph.read_from_file(reader)
        shortest_path = graph.shortest_path(start=1, end=4)

        assert shortest_path is not None, "Shortest path from 1 to 4 should exist"
        assert shortest_path == [1, 2, 4] or shortest_path == [1, 3, 4], "Shortest path from 1 to 4 found incorrectly"

    def test_shortest_path_not_exists(self, create_temp_file):
        file_path = create_temp_file(TXT_LINE_DISCONNECTED)
        reader = Reader(file_path)
        graph_reader_writer = GraphReaderWriterTxt()
        graph = Graph(graph_reader=graph_reader_writer, graph_writer=graph_reader_writer)

        graph.read_from_file(reader)
        shortest_path = graph.shortest_path(start=1, end=4)

        assert shortest_path is None, "Shortest path from 1 to 4 should not exist"

    def test_shortest_path_same_vertex(self, create_temp_file):
        file_path = create_temp_file(TXT_LINE_CONNECTED)
        reader = Reader(file_path)
        graph_reader_writer = GraphReaderWriterTxt()
        graph = Graph(graph_reader=graph_reader_writer, graph_writer=graph_reader_writer)

        graph.read_from_file(reader)
        shortest_path = graph.shortest_path(start=1, end=1)

        assert shortest_path is not None, "Shortest path from 1 to 1 should exist"
        assert shortest_path == [1], "Shortest path from 1 to 1 found incorrectly"
