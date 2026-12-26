import os
from operator import add


class Runs(dict):
    def __missing__(self, token):
        run = token[:1] * int(token[1:])
        self[token] = run
        return run


runs = Runs()
input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(input_dir)[0]
fd = os.open(input_dir + "/" + name, os.O_RDONLY)
data = os.read(fd, os.fstat(fd).st_size)
letter_table = bytes.maketrans(b"0123456789\n", b" " * 11)
count_table = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
letter_tokens = data.translate(letter_table).split()
count_tokens = data.translate(count_table).split()
tokens = map(add, letter_tokens, count_tokens)
decoded = b"".join(map(runs.__getitem__, tokens))
out_fd = os.open(output_dir + "/" + name[:-3] + ".out",
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
written = os.writev(out_fd, (decoded, b"\n"))
if written < len(decoded) + 1:
    os.write(out_fd, (decoded + b"\n")[written:])
os._exit(0)
