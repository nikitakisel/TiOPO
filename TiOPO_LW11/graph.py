import os
import io
from typing import Dict, List, Optional, Set, Tuple, Any


class Edge:
    def __init__(self, from_node: int, to_node: int):
        self.from_node = from_node
        self.to_node = to_node
        self.weight = 1

    def __repr__(self):
        return f"Edge(from={self.from_node}, to={self.to_node})"


class GraphReader:
    def load_adjacency_list(self, reader: 'Reader') -> Dict[int, List[int]]:
        raise NotImplementedError


class GraphWriter:
    def save_adjacency_matrix(self, writer: 'Writer', adjacency_matrix: List[List[int]]) -> None:
        raise NotImplementedError


class Graph:
    _incidence_matrix: Optional[List[List[int]]]
    _graph_reader: GraphReader
    _graph_writer: GraphWriter

    def __init__(self, graph_reader: GraphReader, graph_writer: GraphWriter):
        self._incidence_matrix = None
        self._graph_reader = graph_reader
        self._graph_writer = graph_writer

    def read_from_file(self, reader: 'Reader') -> None:
        adjacency_list = self._graph_reader.load_adjacency_list(reader)
        self._convert_from_adjacency_list_to_incidence_matrix(adjacency_list)

    def write_to_file(self, writer: 'Writer') -> None:
        if self._incidence_matrix is None:
            print("Error: Incidence matrix is None. Did you read the graph first?")
            return

        adjacency_matrix = self._convert_incidence_matrix_to_adjacency_matrix(self._incidence_matrix)
        self._graph_writer.save_adjacency_matrix(writer, adjacency_matrix)
        writer.finalize()

    def _convert_from_adjacency_list_to_incidence_matrix(self, adjacency_list: Dict[int, List[int]]) -> None:
        if not adjacency_list:
            self._incidence_matrix = []
            return

        max_vertex_index = 0
        if adjacency_list:
            max_vertex_index = max(max(adjacency_list.keys()),
                                   max(max(v) for v in adjacency_list.values() if v) if adjacency_list.values() else 0)

        num_vertices = max_vertex_index

        temp_edges: List[Edge] = []
        processed_edges: Set[Tuple[int, int]] = set()

        for u, neighbors in adjacency_list.items():
            for v in neighbors:
                sorted_vertices = tuple(sorted((u, v)))

                if sorted_vertices not in processed_edges:
                    temp_edges.append(Edge(from_node=u, to_node=v))
                    processed_edges.add(sorted_vertices)

        num_edges = len(temp_edges)

        self._incidence_matrix = [[0 for _ in range(num_edges)] for _ in range(num_vertices)]

        for edge_index, edge in enumerate(temp_edges):
            self._incidence_matrix[edge.from_node - 1][edge_index] = 1
            self._incidence_matrix[edge.to_node - 1][edge_index] = 1

    def _convert_incidence_matrix_to_adjacency_matrix(self, incidence_matrix: List[List[int]]) -> List[List[int]]:
        num_vertices = len(incidence_matrix)
        if num_vertices == 0:
            return []

        num_edges = len(incidence_matrix[0]) if incidence_matrix else 0

        adjacency_matrix = [[0 for _ in range(num_vertices)] for _ in range(num_vertices)]

        for edge_index in range(num_edges):
            connected_vertices: List[int] = []
            for vertex_index in range(num_vertices):
                if incidence_matrix[vertex_index][edge_index] == 1:
                    connected_vertices.append(vertex_index)

            if len(connected_vertices) == 2:
                u = connected_vertices[0]
                v = connected_vertices[1]
                adjacency_matrix[u][v] = 1
                adjacency_matrix[v][u] = 1
            elif len(connected_vertices) == 1:
                u = connected_vertices[0]
                adjacency_matrix[u][u] = 1

        return adjacency_matrix

    def shortest_path(self, start: int, end: int) -> Optional[List[int]]:
        if self._incidence_matrix is None:
            print("Error: Incidence matrix is None.")
            return None

        start_index = start - 1
        end_index = end - 1

        num_vertices = len(self._incidence_matrix)
        if num_vertices == 0:
            return None

        if not (0 <= start_index < num_vertices and 0 <= end_index < num_vertices):
            print("Error: Start or end vertex is out of bounds.")
            return None

        distances = [float('inf')] * num_vertices
        previous: List[Optional[int]] = [None] * num_vertices
        queue: List[int] = []

        distances[start_index] = 0
        queue.append(start_index)

        head = 0
        while head < len(queue):
            u = queue[head]
            head += 1

            if not self._incidence_matrix or not self._incidence_matrix[0]:
                continue

            for edge_index in range(len(self._incidence_matrix[0])):
                if self._incidence_matrix[u][edge_index] == 1:
                    for v in range(num_vertices):
                        if u != v and self._incidence_matrix[v][edge_index] == 1:
                            if distances[v] == float('inf'):
                                distances[v] = distances[u] + 1
                                previous[v] = u
                                queue.append(v)
                        elif u == v and self._incidence_matrix[v][edge_index] == 1 and u not in queue:
                            if distances[v] == float('inf'):
                                distances[v] = distances[u] + 1
                                previous[v] = u
                                queue.append(v)

        if distances[end_index] == float('inf'):
            return None

        path: List[int] = []
        current = end_index
        while current is not None:
            path.append(current + 1)
            current = previous[current]

        return list(reversed(path))


class Reader:
    _file_path: str
    _lines: List[str]
    _current_line_index: int

    def __init__(self, file_path: str):
        self._file_path = file_path
        self._lines = []
        self._current_line_index = 0

    def prepare_to_read(self) -> None:
        with open(self._file_path, 'r', encoding='utf-8') as f:
            self._lines = [line.strip() for line in f if line.strip()]
        self._current_line_index = 0

    def read_line(self) -> Optional[str]:
        if self._current_line_index >= len(self._lines):
            return None
        line = self._lines[self._current_line_index]
        self._current_line_index += 1
        return line


class Writer:
    _file_path: str
    _buffer: List[str]

    def __init__(self, file_path: str):
        self._file_path = file_path
        self._buffer = []

    def write(self, s: str) -> None:
        self._buffer.append(s)

    def finalize(self) -> None:
        with open(self._file_path, 'w', encoding='utf-8') as f:
            f.writelines(self._buffer)
        self._buffer = []


class GraphReaderWriterHtml(GraphReader, GraphWriter):
    def load_adjacency_list(self, reader: Reader) -> Dict[int, List[int]]:
        adjacency_list: Dict[int, List[int]] = {}
        reader.prepare_to_read()

        while True:
            line = reader.read_line()
            if line is None:
                break

            if "h2" in line:
                mutable_line = line.replace("<h2>", "").replace("</h2>", "").strip()
                items = mutable_line.split(" ")
                if len(items) == 2:
                    try:
                        vertex = int(items[0])
                        neighbor = int(items[1])
                        adjacency_list.setdefault(vertex, []).append(neighbor)
                        adjacency_list.setdefault(neighbor, []).append(vertex)
                    except ValueError:
                        pass
        return adjacency_list

    def save_adjacency_matrix(self, writer: Writer, adjacency_matrix: List[List[int]]) -> None:
        writer.write("<html><head></head><body>\n")
        for row in adjacency_matrix:
            writer.write("<h2>")
            writer.write(" ".join(map(str, row)))
            writer.write("</h2>\n")
        writer.write("</body></html>\n")


class GraphReaderWriterTxt(GraphReader, GraphWriter):
    def load_adjacency_list(self, reader: Reader) -> Dict[int, List[int]]:
        adjacency_list: Dict[int, List[int]] = {}
        reader.prepare_to_read()

        while True:
            line = reader.read_line()
            if line is None:
                break

            items = line.split(" ")
            if len(items) == 2:
                try:
                    vertex = int(items[0])
                    neighbor = int(items[1])
                    adjacency_list.setdefault(vertex, []).append(neighbor)
                    adjacency_list.setdefault(neighbor, []).append(vertex)
                except ValueError:
                    pass
        return adjacency_list

    def save_adjacency_matrix(self, writer: Writer, adjacency_matrix: List[List[int]]) -> None:
        for row in adjacency_matrix:
            writer.write(" ".join(f"{val:2d}" for val in row))
            writer.write("\n")


if __name__ == "__main__":
    temp_dir = "/tmp"
    file_path_read = os.path.join(temp_dir, "input.txt")
    file_path_write = os.path.join(temp_dir, "output.txt")

    reader_instance = Reader(file_path=file_path_read)
    writer_instance = Writer(file_path=file_path_write)

    graph_reader_writer = GraphReaderWriterTxt()

    graph_app = Graph(graph_reader=graph_reader_writer, graph_writer=graph_reader_writer)

    try:
        dummy_input = """
        1 2
        1 3
        2 4
        3 4
        """
        with open(file_path_read, 'w', encoding='utf-8') as f:
            f.write(dummy_input.strip())
        print(f"Dummy input created at: {file_path_read}")

        graph_app.read_from_file(reader_instance)

        path = graph_app.shortest_path(start=1, end=4)
        if path:
            print(f"Shortest path from 1 to 4: {path}")
        else:
            print("No path found from 1 to 4.")

        graph_app.write_to_file(writer_instance)
        print(f"Graph processing complete. Output written to {file_path_write}")

        with open(file_path_write, 'r', encoding='utf-8') as f:
            output_content = f.read()
        print("\nContent of output.txt:")
        print(output_content)

    except Exception as e:
        print(f"Error: {e}")
