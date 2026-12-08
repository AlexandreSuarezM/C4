# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_archive_creation.py                             :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/08 18:38:24 by asuarez           #+#    #+#              #
#    Updated: 2026/12/08 19:28:28 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

import sys
import typing


import sys

try:
    filename = sys.argv[1]

    with open(filename, "r") as f:
        content = f.read()

    print("----- START -----")
    print(content)
    print("----- END -----")

    new_content = ""

    for line in content.splitlines(keepends=True):
        if line.endswith("\n"):
            new_content += line[:-1] + "#\n"
        else:
            new_content += line + "#"

    print("\n----- NEW CONTENT -----")
    print(new_content)
    print("----- END NEW CONTENT -----")

    output_filename = input("Enter output filename (or press Enter to skip): ")

    if output_filename:
        with open(output_filename, "w") as f:
            f.write(new_content)

        print(f"File successfully saved to {output_filename}")
    else:
        print("No file saved.")

except FileNotFoundError:
    print("File does not exist.")

except PermissionError:
    print("You don't have permission to read this file.")

except IndexError:
    print("Please provide a filename.")
