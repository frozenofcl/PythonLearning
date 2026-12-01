
# Python Learning

My Python journey.

## Directory Structure

```text
PythonLearning/
├── hello_world.py              # Basic greeting script
├── .gitignore                  # Excludes Python bytecode and cache
│
├── phase_01_basics/            # Core Python fundamentals
│   ├── syntax_basics/          # Basic syntax (comments, variables, printing)
│   │   ├── case_sensitivity.py
│   │   ├── comments.py
│   │   ├── data_types.py
│   │   ├── delete_keyword.py
│   │   └── formatted_print.py
│   │
│   ├── control_flow/           # Conditionals, match-case, and loops
│   │   ├── for_loop.py
│   │   ├── greatest_of_three.py
│   │   ├── match_case.py
│   │   ├── match_case_multiple_patterns.py
│   │   ├── odd_numbers_loop.py
│   │   ├── pass_statement.py
│   │   └── while_loop.py
│   │
│   ├── indexing_basics/        # Indexing and slicing sequences
│   │   ├── forward_indexing.py
│   │   └── reverse_indexing.py
│   │
│   ├── variable_swapping/      # Variable swapping methods
│   │   ├── swap_method_1.py
│   │   ├── swap_method_2.py
│   │   ├── swap_method_3.py
│   │   └── swap_method_4.py
│   │
│   ├── data_structures/        # Python collections
│   │   ├── dictionaries/
│   │   │   └── dictionary_basics.py
│   │   ├── lists/
│   │   │   ├── list_basics.py
│   │   │   ├── list_indexing.py
│   │   │   ├── list_mapping.py
│   │   │   ├── list_operations.py
│   │   │   ├── list_sorting_reverse.py
│   │   │   ├── list_unique_elements.py
│   │   │   └── merge_sort.py
│   │   ├── sets/
│   │   │   └── set_basics.py
│   │   ├── strings/
│   │   │   ├── excel_column_name.py
│   │   │   ├── max_vowels_in_substring.py
│   │   │   ├── reverse_vowels.py
│   │   │   ├── reverse_words_in_sentence.py
│   │   │   ├── string_basics.py
│   │   │   ├── string_length.py
│   │   │   ├── string_methods.py
│   │   │   ├── string_palindrome.py
│   │   │   ├── string_sorting.py
│   │   │   └── substrings.py
│   │   └── tuples/
│   │       └── tuple_basics.py
│   │
│   └── math_algorithms/        # Numerical calculations and RSA cryptography
│       ├── digital_root.py
│       ├── odd_number_count_formula.py
│       ├── odd_number_count_loop.py
│       ├── prime_check_sympy.py
│       ├── prime_number_range.py
│       └── rsa_cryptography.py
│
├── patterns/                   # Console shape printing scripts
│   ├── hollow_rectangle.py
│   ├── hollow_square.py
│   ├── inverted_numeric_triangle.py
│   ├── numeric_pyramid.py
│   └── right_angle_triangle.py
│
├── network_lab/                # Socket network labs and error check algorithms
│   ├── asynchronous_communication/
│   │   ├── client.py
│   │   └── server.py
│   ├── crc.py                  # Cyclic Redundancy Check
│   ├── lrc.py                  # Longitudinal Redundancy Check
│   └── vrc.py                  # Vertical Parity Check
│
└── whitespace_interpreter/     # Whitespace language interpreter and programs
    ├── README.md
    ├── echo.ws
    ├── echo_annotated.txt
    ├── generate_echo.py
    ├── generate_whitespace.py
    ├── helloworld.ws
    ├── helloworld_annotated.txt
    └── run_whitespace.py
```

## Running the Scripts

Execute any script using the python command:
```bash
python <path_to_file.py>
```

### Running Socket Communication
1. Start the server:
   ```bash
   python network_lab/asynchronous_communication/server.py
   ```
2. Start the client in a separate terminal:
   ```bash
   python network_lab/asynchronous_communication/client.py
   ```

## Configuration Note
- All codebase files are named in `snake_case`.
- Bytecode directories (`__pycache__/` and `.pyc` files) are untracked via `.gitignore`.



<hr>

<p align="center">
  <a href="https://frozenn.in">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/frozenofcl/Archive/main/frozen-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/frozenofcl/Archive/main/frozen-light.svg">
      <img alt="Frozen" src="https://raw.githubusercontent.com/frozenofcl/Archive/main/frozen-light.svg">
    </picture>
  </a>
</p>

<hr>
