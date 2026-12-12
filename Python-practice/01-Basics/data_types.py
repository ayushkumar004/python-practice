"""data_types.py - Demonstrates built-in Python data types and mutability basics."""


def main() -> None:
    integer_val = 42
    float_val = 3.14159
    text_val = "Python 3"
    bool_val = True
    none_val = None

    list_val = [1, 2, 3]
    tuple_val = (10, 20)
    set_val = {"Java", "Python", "SQL"}
    dict_val = {"name": "Aarav", "branch": "CSE"}

    samples = [
        integer_val,
        float_val,
        text_val,
        bool_val,
        none_val,
        list_val,
        tuple_val,
        set_val,
        dict_val,
    ]

    for item in samples:
        print(f"Value: {item!r:<32} Type: {type(item).__name__}")

    # Mutability check: lists can be modified in place
    list_val.append(4)
    print("Updated list:", list_val)


if __name__ == "__main__":
    main()
