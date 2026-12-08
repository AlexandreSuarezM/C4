# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_vault_security.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/08 19:41:05 by asuarez           #+#    #+#              #
#    Updated: 2026/12/08 19:50:20 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

' actioon= is a variable that if its not provided it takes read'
'becase pyhon can run code and raise exceptions we use with'
'with closes the open in this case '
'would it be the same as a finally block '
'context manager'
'__enter__()'
'__exit__()'
'with block terminates the document after it '

def secure_archive(filename, action="read", content=""):
    try:
        if action == "read":
            with open(filename, "r") as f:
                data = f.read()
                return (True, data)

        elif action == "write":
            with open(filename, "w") as f:
                f.write(content)
                return (True, "File successfully written.")

        else:
            return (False, "Invalid action. Use 'read' or 'write'.")

    except FileNotFoundError:
        return (False, "File does not exist.")

    except PermissionError:
        return (False, "Permission denied.")

    except OSError as e:
        return (False, f"File error: {e}")
