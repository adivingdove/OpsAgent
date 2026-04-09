import logging
import os
import re
import sys

ANSI_ESCAPE = re.compile(r'\x1B\[[0-?]*[ -/]*[@-~]')

class Tee:
    def __init__(self, console_stream, file_stream):
        """
        Tee: Send stdout/stderr to both console (with color) and file (without ANSI codes)

        Args:
            console_stream: Typically sys.__stdout__ or sys.__stderr__
            file_stream: A file handle opened in text mode
        """
        self.console_stream = console_stream
        self.file_stream = file_stream

    def remove_non_gbk_chars(self, text):
        return ''.join(c if c.encode('gbk', errors='ignore') else '?' for c in text)

    def write(self, data):
        # Write to console (retain color)
        self.console_stream.write(data)
        self.console_stream.flush()

        # Write to file (strip ANSI color codes)
        clean_data = ANSI_ESCAPE.sub('', data)
        try:
            self.file_stream.write(clean_data)
        except UnicodeEncodeError:
            clean_data = self.remove_non_gbk_chars(clean_data)
            self.file_stream.write(clean_data)
        self.file_stream.flush()

    def flush(self):
        self.console_stream.flush()
        self.file_stream.flush()

def get_logger(save_dir, task_name):
    os.makedirs(save_dir, exist_ok=True)

    logger = logging.getLogger(task_name)
    logger.setLevel(logging.DEBUG)

    if logger.hasHandlers():
        logger.handlers.clear()

    log_file_name = f'{task_name}.log'
    log_file_path = os.path.join(save_dir, log_file_name)

    # 文件日志 handler
    file_handler = logging.FileHandler(log_file_path, mode='w+')
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter('%(asctime)s [%(levelname)s]: %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)

    # 控制台 handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter('[%(levelname)s]: %(message)s')
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)

    # --- Tee stdout/stderr ---
    tee_file = open(log_file_path, 'a', buffering=1)  # line-buffered
    sys.stdout = Tee(sys.__stdout__, tee_file)
    sys.stderr = Tee(sys.__stderr__, tee_file)

    return logger
