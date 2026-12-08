# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    a.py                                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/08 19:30:19 by asuarez           #+#    #+#              #
#    Updated: 2026/12/08 19:30:23 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #


import sys

try:
    filename = sys.argv[1]

    with open(filename, "r") as f:
        content = f.read()

    print("----- START -----")
    print(content)
    print("----- END -----")

    # Add # at the end of each line
    new_content = ""

    for line in content.splitlines(keepends=True):
        if line.endswith("\n"):
            new_content += line[:-1] + "#\n"
        else:
            new_content += line + "#"

    # Display the modified content
    print("\n----- NEW CONTENT -----")
    print(new_content)
    print("----- END NEW CONTENT -----")

    # Get output filename without input()
    print("Enter output filename (or press Enter to skip): ", end="")
    output_filename = sys.stdin.readline().rstrip("\n")

    if output_filename:
        with open(output_filename, "w") as f:
            f.write(new_content)

        print(f"File successfully saved to {output_filename}")
    else:
        print("No file saved.")

except FileNotFoundError as e:
    print(f"ERROR: {e}", file=sys.stderr)

except PermissionError as e:
    print(f"ERROR: {e}", file=sys.stderr)

except IndexError:
    print("ERROR: Please provide a filename.", file=sys.stderr)
