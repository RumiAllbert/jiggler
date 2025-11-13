#!/usr/bin/env python3
"""
Mouse Jiggler Script - EDUCATIONAL PURPOSES ONLY

This script demonstrates automation concepts by simulating mouse movements and keyboard input.
It keeps your computer active by moving the mouse and typing sentence-like content.

⚠️ DISCLAIMER: This tool is provided for EDUCATIONAL AND RESEARCH PURPOSES ONLY.
Using automation tools to circumvent workplace monitoring may violate employment agreements.
Use responsibly and only in environments where you have explicit permission.

The authors and contributors are not responsible for any consequences resulting from
the use or misuse of this software.
"""

import argparse
import platform
import random
import signal
import sys
import time

import pyautogui


class MouseJiggler:
    def __init__(
        self, min_interval: int = 20, max_interval: int = 40, verbose: bool = True
    ):
        """
        Initialize the Mouse Jiggler.

        Args:
            min_interval: Minimum seconds between actions
            max_interval: Maximum seconds between actions
            verbose: Whether to print status messages
        """
        if min_interval < 1 or max_interval < 1:
            raise ValueError("Intervals must be at least 1 second")
        if min_interval > max_interval:
            raise ValueError("min_interval must be <= max_interval")

        self.min_interval = min_interval
        self.max_interval = max_interval
        self.verbose = verbose
        self.running = True
        self.action_count = 0

        # Check platform compatibility
        self._check_platform()

        # Get screen dimensions with error handling
        try:
            self.screen_width, self.screen_height = pyautogui.size()
            if self.screen_width <= 0 or self.screen_height <= 0:
                raise ValueError("Invalid screen dimensions detected")
        except Exception as e:
            raise RuntimeError(
                f"Failed to get screen dimensions: {e}. "
                f"Make sure you have proper display access."
            ) from e

        # Safety setting - prevent accidental actions if mouse moves to corner
        pyautogui.FAILSAFE = True

        # Set up signal handler for graceful shutdown
        signal.signal(signal.SIGINT, self.signal_handler)

        # Platform-specific signal handling
        if platform.system() != "Windows":
            signal.signal(signal.SIGTERM, self.signal_handler)

        # Sample sentences and words for more realistic typing
        self.sample_sentences = [
            # Project Management & Planning
            "Working on the quarterly report analysis",
            "Reviewing the project requirements document",
            "Preparing for the team meeting tomorrow",
            "Updating the project timeline and milestones",
            "Planning the next sprint activities",
            "Creating user stories for upcoming features",
            "Reviewing project status and deliverables",
            "Coordinating project resources and timelines",
            "Drafting the project proposal document",
            "Evaluating project risks and mitigation strategies",
            "Scheduling team standup meetings for next week",
            "Prioritizing backlog items for the next release",
            # Technical Development
            "Analyzing the customer feedback data",
            "Researching best practices for implementation",
            "Writing documentation for the new feature",
            "Testing the latest version of the application",
            "Reviewing code changes and pull requests",
            "Optimizing database query performance",
            "Refactoring legacy code for better maintainability",
            "Implementing new API endpoints for the service",
            "Debugging performance issues in production",
            "Setting up continuous integration pipelines",
            "Configuring deployment environments",
            "Writing unit tests for the new module",
            "Reviewing technical architecture decisions",
            "Investigating bug reports from QA team",
            "Integrating third-party API services",
            "Optimizing application startup time",
            "Implementing caching strategies",
            "Reviewing security audit findings",
            # Analysis & Research
            "Conducting market research and analysis",
            "Analyzing user behavior metrics",
            "Reviewing competitor product features",
            "Evaluating technology stack options",
            "Researching industry trends and patterns",
            "Analyzing system performance metrics",
            "Reviewing user survey responses",
            "Conducting technical feasibility study",
            "Analyzing cost-benefit tradeoffs",
            "Reviewing data analytics dashboards",
            # Communication & Coordination
            "Coordinating with the development team",
            "Preparing presentation materials for stakeholders",
            "Drafting email updates for project status",
            "Scheduling one-on-one meetings with team members",
            "Preparing agenda for the weekly sync meeting",
            "Reviewing meeting notes and action items",
            "Coordinating cross-functional team activities",
            "Drafting technical specifications document",
            "Preparing demo materials for client presentation",
            "Following up on pending action items",
            "Coordinating release planning activities",
            "Reviewing vendor proposals and contracts",
            # Documentation & Knowledge
            "Writing technical documentation",
            "Creating user guide materials",
            "Updating wiki pages with latest changes",
            "Documenting API usage examples",
            "Creating training materials for new team members",
            "Writing post-mortem analysis report",
            "Documenting system architecture diagrams",
            "Creating troubleshooting guides",
            "Updating process documentation",
            "Writing blog post about recent improvements",
            # Quality & Operations
            "Reviewing test coverage reports",
            "Analyzing production error logs",
            "Monitoring system health metrics",
            "Reviewing security compliance checklist",
            "Preparing incident response procedures",
            "Analyzing customer support ticket trends",
            "Reviewing backup and recovery procedures",
            "Evaluating scalability requirements",
            "Preparing disaster recovery plan",
            "Reviewing service level agreements",
        ]

        self.random_words = [
            # Technical Terms
            "implementation",
            "analysis",
            "development",
            "optimization",
            "research",
            "documentation",
            "testing",
            "coordination",
            "planning",
            "review",
            "architecture",
            "framework",
            "methodology",
            "strategy",
            "evaluation",
            "integration",
            "deployment",
            "monitoring",
            "maintenance",
            "support",
            # Additional Technical Terms
            "refactoring",
            "debugging",
            "profiling",
            "benchmarking",
            "prototyping",
            "scalability",
            "reliability",
            "performance",
            "security",
            "compliance",
            "automation",
            "orchestration",
            "containerization",
            "virtualization",
            "migration",
            "validation",
            "verification",
            "certification",
            "accreditation",
            "standardization",
            # Business Terms
            "stakeholder",
            "deliverable",
            "milestone",
            "roadmap",
            "backlog",
            "sprint",
            "iteration",
            "release",
            "deployment",
            "rollout",
            "metrics",
            "analytics",
            "insights",
            "dashboard",
            "reporting",
            "collaboration",
            "communication",
            "alignment",
            "synchronization",
            "coordination",
        ]

        if self.verbose:
            print("🖱️  Mouse Jiggler started!")
            print(f"📺 Screen size: {self.screen_width}x{self.screen_height}")
            print(f"⏱️  Interval: {min_interval}-{max_interval} seconds")
            print("⌨️  Enhanced typing: sentence-like content every ~2 actions")
            print("🛑 Press Ctrl+C to stop")
            print("⚠️  Move mouse to top-left corner to emergency stop")
            print("-" * 50)

    def _check_platform(self) -> None:
        """Check platform compatibility and print warnings if needed."""
        system = platform.system()
        if self.verbose:
            print(f"🖥️  Platform: {system} {platform.release()}")

        if system == "Darwin":  # macOS
            if self.verbose:
                print(
                    "ℹ️  Note: macOS may require Accessibility permissions for mouse/keyboard control"
                )
                print("   Go to System Settings > Privacy & Security > Accessibility")
        elif system == "Linux":
            if self.verbose:
                print("ℹ️  Note: Linux may require X11 or Wayland permissions")
        elif system == "Windows":
            if self.verbose:
                print("ℹ️  Note: Windows should work out of the box")

    def signal_handler(self, signum, frame):
        """Handle Ctrl+C and termination signals gracefully"""
        if self.verbose:
            print("\n🛑 Stopping mouse jiggler...")
        self.running = False
        sys.exit(0)

    def move_mouse_randomly(self) -> None:
        """Move mouse to a random position"""
        try:
            # Move to a random position within the screen bounds
            # Keep away from edges to avoid triggering screen corners
            margin = 100
            x = random.randint(margin, self.screen_width - margin)
            y = random.randint(margin, self.screen_height - margin)

            # Move smoothly to the position
            duration = random.uniform(0.5, 1.5)
            pyautogui.moveTo(x, y, duration=duration)

            if self.verbose:
                print(f"🖱️  Moved mouse to ({x}, {y})")
        except Exception as e:
            if self.verbose:
                print(f"⚠️  Error moving mouse: {e}")
            raise

    def move_mouse_slightly(self) -> None:
        """Move mouse slightly from current position"""
        try:
            current_x, current_y = pyautogui.position()

            # Small random movement
            dx = random.randint(-50, 50)
            dy = random.randint(-50, 50)

            new_x = max(10, min(self.screen_width - 10, current_x + dx))
            new_y = max(10, min(self.screen_height - 10, current_y + dy))

            duration = random.uniform(0.3, 0.8)
            pyautogui.moveTo(new_x, new_y, duration=duration)

            if self.verbose:
                print(f"🖱️  Jiggled mouse by ({dx}, {dy})")
        except Exception as e:
            if self.verbose:
                print(f"⚠️  Error jiggling mouse: {e}")
            raise

    def type_sentence_content(self) -> None:
        """Type sentence-like content and then delete it"""
        try:
            content_type = random.choice(["full_sentence", "partial_sentence", "words"])

            if content_type == "full_sentence":
                # Type a full sentence
                text = random.choice(self.sample_sentences)
            elif content_type == "partial_sentence":
                # Type part of a sentence
                sentence = random.choice(self.sample_sentences)
                words = sentence.split()
                text = " ".join(words[: random.randint(2, min(5, len(words)))])
            else:
                # Type a few random work-related words
                num_words = random.randint(2, 4)
                text = " ".join(random.choices(self.random_words, k=num_words))

            # Add some variation - sometimes add punctuation
            if random.random() < 0.3:
                text += random.choice([".", ",", ":", ";"])

            # Type the text with realistic timing
            typing_speed = random.uniform(0.05, 0.15)  # Realistic typing speed
            pyautogui.write(text, interval=typing_speed)

            # Wait a moment to simulate reading/thinking
            pause_time = random.uniform(1.0, 2.5)
            time.sleep(pause_time)

            # Delete the text
            for _ in range(len(text)):
                if not self.running:
                    break
                pyautogui.press("backspace")
                time.sleep(random.uniform(0.02, 0.08))  # Realistic deletion speed

            if self.verbose:
                print(f"⌨️  Typed and deleted: '{text}' ({len(text)} chars)")
        except Exception as e:
            if self.verbose:
                print(f"⚠️  Error typing content: {e}")
            raise

    def perform_action(self) -> None:
        """Perform a random action with increased typing frequency"""
        self.action_count += 1

        try:
            # Every other action (50% chance), do typing
            # Otherwise alternate between mouse movements
            if self.action_count % 2 == 0:
                # Even action count - type content
                self.type_sentence_content()
            else:
                # Odd action count - move mouse
                if random.random() < 0.7:
                    self.move_mouse_slightly()
                else:
                    self.move_mouse_randomly()
        except pyautogui.FailSafeException:
            if self.verbose:
                print("\n🛑 FAILSAFE triggered! Mouse moved to corner. Stopping...")
            self.running = False
            raise

    def run(self) -> None:
        """Main loop"""
        try:
            while self.running:
                # Perform an action
                self.perform_action()

                if not self.running:
                    break

                # Wait for a random interval
                sleep_time = random.randint(self.min_interval, self.max_interval)
                if self.verbose:
                    print(
                        f"😴 Sleeping for {sleep_time} seconds... (Action #{self.action_count})"
                    )

                # Sleep in smaller chunks to allow for interruption
                for _ in range(sleep_time):
                    if not self.running:
                        break
                    time.sleep(1)

                if self.verbose:
                    print()  # Empty line for readability

        except KeyboardInterrupt:
            self.signal_handler(None, None)
        except pyautogui.FailSafeException:
            # Already handled in perform_action
            pass
        except Exception as e:
            if self.verbose:
                print(f"❌ Error occurred: {e}")
            self.running = False
            raise


def main() -> None:
    """Main function with command-line argument parsing"""
    parser = argparse.ArgumentParser(
        description="Mouse Jiggler - Educational automation tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
⚠️  EDUCATIONAL PURPOSES ONLY ⚠️

This tool is provided for educational and research purposes only.
Using automation tools to circumvent workplace monitoring may violate employment agreements.
Use responsibly and only in environments where you have explicit permission.
        """,
    )

    parser.add_argument(
        "--min-interval",
        type=int,
        default=20,
        metavar="SECONDS",
        help="Minimum seconds between actions (default: 20)",
    )

    parser.add_argument(
        "--max-interval",
        type=int,
        default=40,
        metavar="SECONDS",
        help="Maximum seconds between actions (default: 40)",
    )

    parser.add_argument(
        "--quiet",
        "-q",
        action="store_true",
        help="Suppress status messages (quiet mode)",
    )

    parser.add_argument("--version", "-v", action="version", version="%(prog)s 0.1.0")

    args = parser.parse_args()

    # Validate arguments
    if args.min_interval < 1 or args.max_interval < 1:
        print("❌ Error: Intervals must be at least 1 second")
        sys.exit(1)

    if args.min_interval > args.max_interval:
        print("❌ Error: min-interval must be <= max-interval")
        sys.exit(1)

    if not args.quiet:
        print("🎯 Starting Enhanced Mouse Jiggler...")
        print("⚠️  EDUCATIONAL PURPOSES ONLY - Use responsibly!")

    try:
        # Create and run the jiggler
        jiggler = MouseJiggler(
            min_interval=args.min_interval,
            max_interval=args.max_interval,
            verbose=not args.quiet,
        )
        jiggler.run()
    except KeyboardInterrupt:
        if not args.quiet:
            print("\n🛑 Interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
