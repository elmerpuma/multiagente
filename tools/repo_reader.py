class RepoReader:
    def read_file(self, path):
        with open(path, 'r') as f:
            return f.read()
