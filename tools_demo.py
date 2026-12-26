
def get_time_zone(city):
    """A safe demonstration tool; does not access the internet."""
    known_cities = {
        "London": "Europe/London",
        "Tokyo": "Asia/Tokyo",
        "New York": "America/New_York",
        "Guntur": "Asia/Kolkata"
    }

    if city not in known_cities:
        return {"error": "City is not in the demonstration list."}

    return {
        "city": city,
        "time_zone": known_cities[city]
    }


# Only explicitly registered functions can be called.
TOOLS = {
    "get_time_zone": get_time_zone
}


def dispatch_tool(name, arguments):
    """Validate and execute an allowed tool call."""

    if name not in TOOLS:
        return {
            "ok": False,
            "error": f"Unknown tool: {name}"
        }

    if not isinstance(arguments, dict):
        return {
            "ok": False,
            "error": "Arguments must be a dictionary."
        }

    if name == "get_time_zone":
        if set(arguments) != {"city"}:
            return {
                "ok": False,
                "error": "Expected exactly one argument: city."
            }

        if not isinstance(arguments["city"], str):
            return {
                "ok": False,
                "error": "City must be a string."
            }

    try:
        result = TOOLS[name](**arguments)
        return {
            "ok": True,
            "result": result
        }

    except Exception as error:
        return {
            "ok": False,
            "error": f"Tool execution failed: {error}"
        }


def main():
    print("=== Function Calling Demonstration ===")

    # Valid tool call
    valid = dispatch_tool(
        "get_time_zone",
        {"city": "Guntur"}
    )
    print("Valid call:", valid)

    # Unknown tool call
    invalid = dispatch_tool(
        "delete_everything",
        {}
    )
    print("Unknown tool:", invalid)


if __name__ == "__main__":
    main()
