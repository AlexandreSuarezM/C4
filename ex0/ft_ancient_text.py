# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_ancient_text.py                                 :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/08 18:13:20 by asuarez           #+#    #+#              #
#    Updated: 2026/12/08 19:53:59 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'get name of file read content display has cat would'
'open() opens a file and reurns a stream'

import sys

try:
    filename = sys.argv[1]

    with open(filename, "r") as f:
        print("----- START -----")
        print(f.read())
        print("----- END -----")

except FileNotFoundError:
    print("File does not exist.")

except PermissionError:
    print("You don't have permission to read this file.")

except IndexError:
    print("Please provide a filename.")
