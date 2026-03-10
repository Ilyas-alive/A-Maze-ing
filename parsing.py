import sys


def read_config(path: str) -> dict:

    config = {}
    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' not in line:
                    raise ValueError("Invalid format (missing '=')")
                key, value = line.split('=', 1)
                config[key.strip().upper()] = value.strip()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    return config


def parse_config(config: dict) -> dict:

    required_keys = [
        'WIDTH', 'HEIGHT', 'ENTRY',
        'EXIT', 'OUTPUT_FILE', 'PERFECT'
    ]
    for key in required_keys:
        if key not in config:
            raise ValueError(f"Missing required key: {key}")

    try:
        width = int(config['WIDTH'])
        height = int(config['HEIGHT'])
    except ValueError:
        raise ValueError("WIDTH and HEIGHT must be integers")

    if width < 1 or height < 1:
        raise ValueError("WIDTH and HEIGHT must be positive")

    try:
        entry_x, entry_y = map(int, config['ENTRY'].split(','))
        exit_x, exit_y = map(int, config['EXIT'].split(','))
    except ValueError:
        raise ValueError(
            "ENTRY and EXIT must be in format x,y (e.g. 0,0)"
        )

    if (entry_x, entry_y) == (exit_x, exit_y):
        raise ValueError("ENTRY and EXIT must be different")

    if not (0 <= entry_x < width and 0 <= entry_y < height):
        raise ValueError("ENTRY coordinates are out of bounds")

    if not (0 <= exit_x < width and 0 <= exit_y < height):
        raise ValueError("EXIT coordinates are out of bounds")

    if config['PERFECT'].strip().lower() not in [
        'true', 'false', '1', '0', 'yes', 'no'
    ]:
        raise ValueError("PERFECT must be True or False")
    perfect = config['PERFECT'].strip().lower() in ["true", '1', 'yes']

    seed = None
    constant = True
    if 'SEED' in config:
        try:
            seed = int(config['SEED'])
        except ValueError:
            raise ValueError("SEED must be an integer")
    if not seed:
        constant = False
    forbidden_list = {
                "a_maze_ing.py",
                "Makefile",
                "maze_interactive.py",
                "config.txt",
                "mazegen-1.0.0-py3-none-any.whl",
                "README.md",
                "find_path.py",
                "maze_generator.py",
                "parsing.py",
                "setup.py",
                "test.txt"
    }
    if config['OUTPUT_FILE'] in forbidden_list:
        raise ValueError("output file can't be named after the"
                         " program files names, for example: a_maze_ing.py...")

    return {
        'width': width,
        'height': height,
        'entry': (entry_x, entry_y),
        'exit': (exit_x, exit_y),
        'output_file': config['OUTPUT_FILE'],
        'perfect': perfect,
        'seed': seed,
        'constant': constant
    }
