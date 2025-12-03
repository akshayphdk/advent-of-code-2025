import argparse

DEFAULT_DIAL_SIZE = 100
DEFAULT_DIAL_START_POSITION = 50
DEFAULT_DIAL_POSITION_OF_INTEREST = 0
DEFAULT_DEBUG_ENABLED = False

def get_arg_parser():
    parser = argparse.ArgumentParser(
        prog='Advent of Code 2025 - Day 1',
    )
    parser.add_argument(
        '-d', '--dial_size',
        type=int,
        default=DEFAULT_DIAL_SIZE,
        help='The size of the dial'
    )
    parser.add_argument(
        '-p', '--dial_position_of_interest',
        type=int,
        default=DEFAULT_DIAL_POSITION_OF_INTEREST,
        help='The position of interest on the dial to count'
     )
    parser.add_argument(
        '-s', '--dial_start_position',
        type=int,
        default=DEFAULT_DIAL_START_POSITION,
        help='The starting position of the dial'
    )
    parser.add_argument(
        '-f', '--file',
        type=str,
        required=True,
        help='The input file containing the dial rotations'
    )
    parser.add_argument(
        '-v', '--debug',
        action='store_true',
        help='Enable debug output'
    )
    return parser


def interpret_line(line: str) -> int:
    if line.startswith('L'):
        return -int(line[1:])
    if line.startswith('R'):
        return int(line[1:])
    return 0

def find_secret_password(args: argparse.Namespace) -> int:
    counter = 0
    dial_position = args.dial_start_position
    dial_rotations = args.file
    try:
        with open(dial_rotations, 'r') as rotations:
            for line in rotations:
                dial_rotation = interpret_line(line)
                dial_position = (dial_position + dial_rotation) % args.dial_size
                if dial_position == args.dial_position_of_interest:
                    counter += 1 
                if args.debug:
                    print(f'Line: {line.strip()} Dial rotation: {dial_rotation} Dial position: {dial_position}')
        return counter
    except FileNotFoundError:
        raise FileNotFoundError(f'File not found: {dial_rotations}')

if __name__ == '__main__':
    args = get_arg_parser().parse_args()
    secret_password = find_secret_password(args)
    
    print(f'Secret password: {secret_password}')