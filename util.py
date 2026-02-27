import os
from typing import Optional
from bs4 import BeautifulSoup

def append_word_to_file(word: str, filename: str = "words.txt"):
    """Append a word to the words file."""
    # Use utf-8-sig to write UTF-8 with BOM for better Cyrillic support
    mode = "a" if os.path.exists(filename) else "w"
    with open(filename, mode, encoding="utf-8-sig") as f:
        f.write(word + "\n")

def save_checkpoint(url: str, filename: str = "lastCheckpoint.txt"):
    """Save the current URL as a checkpoint."""
    with open(filename, "w", encoding="utf-8-sig") as f:
        f.write(url)

def load_checkpoint(filename: str = "lastCheckpoint.txt") -> Optional[str]:
    """Load the last checkpoint URL if it exists."""
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8-sig") as f:
            return f.read().strip()
    return None

def extract_word_from_page(html_content: str) -> Optional[str]:
    """Extract the main word from the page."""
    soup = BeautifulSoup(html_content, "html.parser")
    
    # Look for the wordsList div and get the first word (current word)
    words_list = soup.find("div", id="wordsList")
    if words_list:
        links = words_list.find_all("a", href=True)
        if links:
            # Get the text from the first link (current word)
            word_text = links[0].get_text().strip()
            if word_text:
                return word_text
    
    # Fallback: Look for the word in the page title or main heading
    word_element = soup.find("h1")
    if word_element:
        return word_element.get_text().strip()
    
    # Fallback: try to find it in meta tags or title
    title = soup.find("title")
    if title:
        # Extract word from title (usually format: "word - словоред")
        title_text = title.get_text().strip()
        if " - " in title_text:
            return title_text.split(" - ")[0].strip()
    
    return None

def find_next_word_url(html_content: str, base_url: str = "https://slovored.com") -> Optional[str]:
    """Find the URL of the next word in alphabetical order."""
    soup = BeautifulSoup(html_content, "html.parser")
    
    # Find the wordsList div
    words_list = soup.find("div", id="wordsList")
    if not words_list:
        return None
    
    # Get all word links in the list
    links = words_list.find_all("a", href=True)
    
    # The list shows: [current word, next word, ...]
    # So we want the second word in the list (index 1) for the next word
    if len(links) >= 2:
        href = links[1].get("href", "")
        if href.startswith("http"):
            return href
        elif href.startswith("/"):
            return base_url + href
        else:
            return base_url + "/" + href
    
    return None
