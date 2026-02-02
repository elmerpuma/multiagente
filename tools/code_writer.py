class CodeWriter:
    def write_file(self, path, content):
        with open(path, 'w') as f:
            f.write(content)
