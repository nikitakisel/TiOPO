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
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]


EXPECTED_HTML_ADJACENCY_MATRIX_CONNECTED = """<html><head></head><body>
<h2>0 1 1 0</h2>
<h2>1 0 0 1</h2>
<h2>1 0 0 1</h2>
<h2>0 1 1 0</h2>
</body></html>
"""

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
    def _creator(content: str, file_extension: str = "txt") -> str:
        file_path = tmp_path / f"{uuid.uuid4()}.{file_extension}"
        file_path.write_text(content, encoding="utf-8")
        return str(file_path)

    return _creator


class TestGraphOperations:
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
