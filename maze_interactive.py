import random
from maze_generator import MazeGenerator
from find_path import find_path


class MazeInteractive:

    def __init__(self, config: dict):
        self.config = config
        self.show_path = False
        self.wall_color = "\033[37m"
        self.reset = "\033[0m"

        self.colors = {
            'white': "\033[37m",
            'blue': "\033[34m",
            'magenta': "\033[35m",
            'cyan': "\033[36m",
            'yellow': "\033[33m",
            'green': "\033[32m",
        }

        self.generate_new_maze()

    def generate_new_maze(self) -> None:
        self.generator = MazeGenerator(
                self.config['width'],
                self.config['height'],
                self.config['seed'],
                self.config['constant']
        )

        self.generator.set_entry_exit(
                                    self.config['entry'],
                                    self.config['exit']
        )
        self.maze = self.generator.generate(self.config['perfect'])

        self.path = find_path(
                self.maze,
                self.config['entry'],
                self.config['exit'],
                self.config['width'],
                self.config['height']
        )

        if not self.config['constant']:
            self.config['seed'] = random.randint(1, 1000)

    def run(self) -> None:

        try:
            while True:

                print("\033[2J\033[H", end="")
                path_to_show = self.path if self.show_path else ""
                self.generator.display(path_to_show, self.wall_color)

                print("\n" + "="*50)
                print("COMMANDS:")
                print("  [r] - Regenerate a new maze")
                print(f"  [p] - {'Hide' if self.show_path else 'Show'} path")
                print("  [c] - Change wall color")
                print("  [q] - Quit")
                print("=" * 50)

                cmd = input("\nEnter command: ").lower().strip()

                if cmd == 'q':
                    print("\033[2J\033[H")
                    break

                elif cmd == 'r':
                    self.generate_new_maze()

                elif cmd == 'p':
                    self.show_path = not self.show_path
                elif cmd == 'c':
                    print("\nSelect color:")
                    for name, code in self.colors.items():
                        print(f"  {name}")
                    color = input("Choose color: ").lower().strip()
                    if color in self.colors:
                        self.wall_color = self.colors[color]
                    else:
                        print("Invalid choice!")
                    input("Press Enter to continue...")
                else:
                    print("Unknown command!")
                    input("Press Enter to continue...")
        except (KeyboardInterrupt, EOFError):
            print("\n\nInterrupted by user.")
        finally:
            print("\033[2J\033[H")
