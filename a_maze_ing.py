import sys
from parsing import read_config, parse_config
from maze_generator import MazeGenerator
from find_path import find_path
from maze_interactive import MazeInteractive


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_in.py config.txt")
        sys.exit(1)

    try:

        config = parse_config(read_config(sys.argv[1]))

        generator = MazeGenerator(config['width'], config['height'],
                                  config['seed'], config['constant'])

        generator.set_entry_exit(config['entry'], config['exit'])

        generator.generate(config['perfect'])

        path = find_path(
                generator.grid,
                config['entry'],
                config['exit'],
                config['width'],
                config['height']
        )

        generator.save_to_file(config['output_file'], path)
        print(f"Maze saved to {config['output_file']}")

        generator.display(path)
        print("\n" + "="*50)
        response = input("Enter interactive mode? (y/n): ").lower().strip()
        if response == 'y':
            interactive = MazeInteractive(config)
            interactive.run()

    except FileNotFoundError as e:
        print(f"Error: Config file not found - {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: Invalid configuration - {e}")
        sys.exit(1)
    except KeyError as e:
        print(f"Error: Missing configuration key - {e}")
        sys.exit(1)
    except IOError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except (KeyboardInterrupt, EOFError):
        print("\nYou interrupt the program.")
        sys.exit(1)


if __name__ == "__main__":
    main()
