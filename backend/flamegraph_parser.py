
def parse_folded_file(file_path):
    root = {
        "name": "Python Application",
        "value": 0,
        "children": []
    }

    nodes = {}

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            try:
                stack, count = line.rsplit(" ", 1)
                count = int(count)
            except ValueError:
                continue

            frames = stack.split(";")

            # Remove thread ID from displayed stack
            if frames and frames[0].startswith("tid:"):
                frames = frames[1:]

            root["value"] += count
            current = root
            path = ()

            for frame in frames:
                path += (frame,)

                if path not in nodes:
                    child = {
                        "name": frame,
                        "value": 0,
                        "children": []
                    }

                    nodes[path] = child
                    current["children"].append(child)

                current = nodes[path]
                current["value"] += count

    return root


if __name__ == "__main__":
    data = parse_folded_file("tachyonpulse_active.folded")

    import json

    with open("flamegraph.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("Flamegraph JSON generated successfully!")
    print("Total samples:", data["value"])
