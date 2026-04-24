import tools_integration


def main() -> int:
    inventory = tools_integration.export_tool_inventory()
    print(f"Tool inventory written to: {inventory['config_path']}")

    missing_tools: list[str] = []
    for tool_name, status in inventory["tools"].items():
        location = status["path"] or "NOT FOUND"
        print(f"{tool_name}: {location}")
        if not status["available"]:
            missing_tools.append(tool_name)

    if missing_tools:
        print("Missing tools: " + ", ".join(missing_tools))
    else:
        print("All configured forensic tools are available.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
