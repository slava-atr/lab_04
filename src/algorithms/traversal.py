def flatten_list_recursive(data: list) -> list[int]:
    if not isinstance(data, list):
        raise TypeError(
            f"Объект '{data}' имеет некорректный тип данных "
            f"{type(data).__name__}. Ожидается 'list'"
        )

    result = []
    def traverse(items):
        for item in items:
            if type(item) is int:
                result.append(item)
            elif isinstance(item, list):
                traverse(item)
            else:
                raise TypeError(
                    f"Объект '{item}' имеет некорректный тип данных "
                    f"{type(item).__name__}. Ожидается 'list' или 'int'"
                )
        return
    
    traverse(data)
    return result


def flatten_list_iterative(data: list) -> list[int]:
    if not isinstance(data, list):
        raise TypeError(
            f"Объект '{data}' имеет некорректный тип данных "
            f"'{type(data).__name__}'. Ожидается 'list'"
        )
    
    stack = [data]
    result = []
    
    while stack:
        item = stack.pop()
        if type(item) is int:
            result.append(item)
        elif isinstance(item, list):
            stack.extend(reversed(item))
        else:
            raise TypeError(
                f"Объект '{item}' имеет некорректный тип данных "
                f"{type(item).__name__}. Ожидается 'list' или 'int'"
                )

    return result