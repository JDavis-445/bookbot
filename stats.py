def word_total(text):
    words = text.split()
    total = len(words)
    return total

def character(symbols):
    symbol_dict = {}
    for symbol in symbols:
        ch = symbol.lower()
        if ch not in symbol_dict:
            symbol_dict[ch] = 1
        else:
            symbol_dict[ch] = symbol_dict[ch] + 1
    return symbol_dict

def sort_on(item):
    return item["num"]


def sorted_counts(counts):
    items = []
    for ch, n in counts.items(): 
        items.append({"char": ch, "num": n})
    items.sort(reverse = True, key=sort_on)
    return items
