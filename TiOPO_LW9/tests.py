import pytest
from unittest.mock import MagicMock
from graph import Graph, Reader, Writer, GraphReader, GraphWriter


@pytest.fixture
def common_adjacency_lists():
    return {
        "connected": {
            1: [2, 3],
            2: [1, 4],
            3: [1, 4],
            4: [2, 3]
        },
        "disconnected": {
            1: [2],
            2: [1],
            3: [4],
            4: [3]
        }
    }


class TestGraphWithMocks:

    def test_read_graph_and_vertex_count(self, common_adjacency_lists):
        mock_graph_reader = MagicMock(spec=GraphReader)
        mock_graph_writer = MagicMock(spec=GraphWriter)
        dummy_reader = MagicMock(spec=Reader)
        dummy_writer = MagicMock(spec=Writer)

        mock_graph_reader.load_adjacency_list.return_value = common_adjacency_lists["connected"]
        mock_graph_writer.save_adjacency_matrix.return_value = None
        dummy_writer.finalize.return_value = None

        graph = Graph(graph_reader=mock_graph_reader, graph_writer=mock_graph_writer)
        graph.read_from_file(dummy_reader)

        mock_graph_reader.load_adjacency_list.assert_called_once_with(dummy_reader)
        assert graph._incidence_matrix is not None
        assert len(graph._incidence_matrix) == 4

        graph.write_to_file(dummy_writer)
        mock_graph_writer.save_adjacency_matrix.assert_called_once()
        dummy_writer.finalize.assert_called_once()

    def test_shortest_path_for_connected_graph(self, common_adjacency_lists):
        mock_graph_reader = MagicMock(spec=GraphReader)
        mock_graph_writer = MagicMock(spec=GraphWriter)
        dummy_reader = MagicMock(spec=Reader)

        mock_graph_reader.load_adjacency_list.return_value = common_adjacency_lists["connected"]

        graph = Graph(graph_reader=mock_graph_reader, graph_writer=mock_graph_writer)
        graph.read_from_file(dummy_reader)

        path = graph.shortest_path(start=1, end=4)

        assert path is not None
        assert path in ([1, 2, 4], [1, 3, 4])

    def test_shortest_path_for_disconnected_graph(self, common_adjacency_lists):
        mock_graph_reader = MagicMock(spec=GraphReader)
        mock_graph_writer = MagicMock(spec=GraphWriter)
        dummy_reader = MagicMock(spec=Reader)

        mock_graph_reader.load_adjacency_list.return_value = common_adjacency_lists["disconnected"]

        graph = Graph(graph_reader=mock_graph_reader, graph_writer=mock_graph_writer)
        graph.read_from_file(dummy_reader)

        path = graph.shortest_path(start=1, end=4)

        assert path is None
