import re

def clean_html_file(input_file: str, output_file: str = 'cleaned.txt') -> None:
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            html_content = f.read()

        text_without_tags = re.sub(r'<[^>]+>', '', html_content)

        clean_lines = [line for line in text_without_tags.splitlines() if line.strip()]
        final_text = '\n'.join(clean_lines)

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(final_text)

    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    clean_html_file('draft.html')