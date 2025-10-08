import sys

def count_food_items(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return {}
    except UnicodeDecodeError:
        print(f"Error: File '{file_path}' is not properly encoded in UTF-8.")
        return {}
    except Exception as e:
        print(f"Error reading file: {e}")
        return {}

    result = {}
    current_category = None
    item_count = 0
    in_category_block = False
    processing_item = False
    expecting_category_name = False

    for i, line in enumerate(lines):
        line = line.rstrip()  # Remove trailing whitespace and newlines

        # Handle dashed line
        if line.startswith('---'):
            if expecting_category_name:
                # This is the closing --- of a category header
                expecting_category_name = False
                in_category_block = True
            else:
                # This is the start of a new category header
                if current_category and item_count > 0:
                    result[current_category] = item_count
                item_count = 0
                processing_item = False
                expecting_category_name = True
                in_category_block = False
            continue

        # Handle category name
        if expecting_category_name and '|' in line and not line.startswith('-'):
            parts = line.split('|')
            if len(parts) == 2:
                current_category = parts[1].strip()
                result[current_category] = 0  # Initialize category
                item_count = 0
                processing_item = False
            else:
                print(f"Debug: Malformed category header skipped: {line}")
                expecting_category_name = False
            continue

        # Handle items within a category
        if in_category_block and current_category and line:
            if not processing_item:
                # Start of a new item
                item_count += 1
                processing_item = True
            continue

        # Empty line indicates potential end of an item
        if not line and in_category_block:
            if processing_item:
                processing_item = False
            continue

    # Handle the last category
    if current_category and item_count > 0:
        result[current_category] = item_count

    return result

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python count_data.py <path_to_text_file>")
        sys.exit(1)

    file_path = sys.argv[1]
    result = count_food_items(file_path)
    print("Output:", result)