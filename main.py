import argparse
from src.conversation import get_orchestrator


# ── Helpers ───────────────────────────────────────────────────────────────

def print_history(history: list[tuple[str, str]]) -> None:
    if not history:
        print("\n  📭 No history yet.\n")
        return
    print("\n  📜 Conversation History:")
    print("  " + "─" * 56)
    for role, message in history:
        icon = "👤" if role == "user" else "🤖"
        prefix = f"  {icon} {role.capitalize()}: "
        # Indent wrapped lines
        lines = message.strip().split("\n")
        print(prefix + lines[0])
        for line in lines[1:]:
            print("     " + line)
    print("  " + "─" * 56 + "\n")


def handle_teach(orch) -> None:
    """3-step guided flow to teach the system a new function."""
    print("\n  📚 Teach mode — enter the details below.")
    print("  (Press Ctrl+C to cancel)\n")
    try:
        function_name = input("  Function name : ").strip()
        print("  Code (paste, then enter a blank line to finish):")

        code_lines = []
        while True:
            line = input()
            if line == "":
                break
            code_lines.append(line)
        code = "\n".join(code_lines)

        explanation = input("\n  Explanation   : ").strip()

        result = orch.teach(function_name, code, explanation)
        print(f"\n  {result}\n")

    except KeyboardInterrupt:
        print("\n\n  ❌ Teach cancelled.\n")


# ── Main Loop ─────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Code Generator — Conversational CLI")
    parser.add_argument(
        "--session",
        type=str,
        default="cli_session",
        help="Session ID (default: cli_session)",
    )
    args = parser.parse_args()

    orch = get_orchestrator(args.session)

    print("\n" + "═" * 60)
    print("  🤖 Code Generator — Powered by Claude-style RAG + Memory")
    print("═" * 60)
    print(f"  Session : {args.session}")
    print("  Commands: /teach  /history  /clear  /quit")
    print("═" * 60 + "\n")

    while True:
        try:
            user_input = input("👤 You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n  👋 Goodbye!\n")
            break

        if not user_input:
            continue

        # ── Built-in commands ─────────────────────────────────────────────
        if user_input.lower() == "/quit":
            print("\n  👋 Goodbye!\n")
            break

        if user_input.lower() == "/history":
            print_history(orch.get_history())
            continue

        if user_input.lower() == "/clear":
            orch.clear()
            print("  ✅ Session cleared.\n")
            continue

        if user_input.lower() == "/teach":
            handle_teach(orch)
            continue

        # ── Normal chat turn ──────────────────────────────────────────────
        try:
            response = orch.chat(user_input)
            print(f"\n🤖 Assistant:\n{response}\n")
        except Exception as e:
            print(f"\n  ❌ Error: {e}\n")


if __name__ == "__main__":
    main()