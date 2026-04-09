from langchain_core.tools import tool
from core.helper.io_util import write_file, read_file

@tool("file_read_tool")
def file_read_tool(file_path: str):
    """
    read contents of a file

    Args:
        file_path: the path of this file
    """
    return read_file(file_path)

@tool("file_write_tool")
def file_write_tool(content: str, file_path: str):
    """
    Write content into a file at the specified path.

    Args:
        content: The content to write into the file.
        file_path: The full path of the file to be written.
    """
    return write_file(content, file_path)
