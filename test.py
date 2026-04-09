import os

def print_tree(path, ignore_dirs=set(), prefix='', max_depth=3):
    if max_depth == 0:
        return
    entries = sorted(os.listdir(path))
    entries = [e for e in entries if e not in ignore_dirs]
    for i, entry in enumerate(entries):
        full_path = os.path.join(path, entry)
        connector = "└── " if i == len(entries)-1 else "├── "
        print(prefix + connector + entry)
        if os.path.isdir(full_path):
            new_prefix = prefix + ("    " if i == len(entries)-1 else "│   ")
            print_tree(full_path, ignore_dirs, new_prefix, max_depth - 1)

# 示例：
print_tree("./", ignore_dirs={"node_modules", ".git", "vue-element-admin"}, max_depth=3)
