
def parse_folded_file(file_path):
    """Read folded stack data and calculate sample counts."""

    stacks = {}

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

            # Remove thread ID so different processes can be compared
            if frames and frames[0].startswith("tid:"):
                frames = frames[1:]

            normalized_stack = ";".join(frames)

            stacks[normalized_stack] = (
                stacks.get(normalized_stack, 0) + count
            )

    return stacks


def compare_profiles(before_file, after_file):
    """Compare two profiling snapshots."""

    before = parse_folded_file(before_file)
    after = parse_folded_file(after_file)

    before_total = sum(before.values())
    after_total = sum(after.values())

    results = []

    all_stacks = set(before) | set(after)

    for stack in all_stacks:
        before_count = before.get(stack, 0)
        after_count = after.get(stack, 0)

        before_percent = (
            before_count / before_total * 100
            if before_total else 0
        )

        after_percent = (
            after_count / after_total * 100
            if after_total else 0
        )

        change = after_percent - before_percent

        if before_count == 0:
            status = "NEW"
        elif after_count == 0:
            status = "REMOVED"
        elif change > 0:
            status = "INCREASED"
        elif change < 0:
            status = "DECREASED"
        else:
            status = "UNCHANGED"

        results.append({
            "stack": stack,
            "before_samples": before_count,
            "after_samples": after_count,
            "before_percent": round(before_percent, 2),
            "after_percent": round(after_percent, 2),
            "change_percent": round(change, 2),
            "status": status
        })

    return results



if __name__ == "__main__":

    before_file = "tachyonpulse.folded"
    after_file = "tachyonpulse_active.folded"

    comparison = compare_profiles(before_file, after_file)

    print("\n========== DIFFERENTIAL PROFILING ==========\n")

    # Sort by the largest percentage changes
    comparison.sort(
        key=lambda result: abs(result["change_percent"]),
        reverse=True
    )

    # Display only the top 10 results
    for result in comparison[:10]:

        # Show only the last 4 frames of the stack
        short_stack = ";".join(
            result["stack"].split(";")[-4:]
        )

        print("Function Stack:", short_stack)
        print("Status:", result["status"])
        print("Before samples:", result["before_samples"])
        print("After samples:", result["after_samples"])
        print("Percentage change:", result["change_percent"])
        print("--------------------------------------------")

    print("\nTotal stacks compared:", len(comparison))
    print("Top results displayed:", min(10, len(comparison)))
