"""Assembler for the educational virtual machine."""

import sys
import yaml
from constants import MIN_ARGC_ASM, TEST_FLAG


def parse_arguments(argv):
    """Parse command line arguments and return a tuple."""
    if len(argv) < MIN_ARGC_ASM:
        return None, None, False
    source_path = argv[1]
    binary_path = argv[2]
    test_mode = len(argv) > MIN_ARGC_ASM and argv[MIN_ARGC_ASM] == TEST_FLAG
    return source_path, binary_path, test_mode


def load_yaml(path):
    """Read yaml file and return list of operations."""
    with open(path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def to_intermediate(program):
    """Convert yaml dicts to list of intermediate tuples."""
    result = []
    for item in program:
        op = item["op"]
        if op == "load_const":
            result.append(("load_const", item["arg"]))
        if op == "read_mem":
            result.append(("read_mem", item["arg"]))
        if op == "write_mem":
            result.append(("write_mem", item["arg"]))
        if op == "unary_minus":
            result.append(("unary_minus", 0))
    return result


def main(argv):
    """Entry point of the assembler."""
    source, binary, test_mode = parse_arguments(argv)
    if source is None:
        print("Usage: python src/assembler.py <src> <bin> [--test]")
        return

    data = load_yaml(source)
    if isinstance(data, dict) and "program" in data:
        program = data["program"]
    else:
        program = data

    intermediate = to_intermediate(program)

    if test_mode:
        print("Intermediate representation:")
        for item in intermediate:
            print(item)


if __name__ == "__main__":
    main(sys.argv)