# This is a sample Python script.
import os
from graph import *
# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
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

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
