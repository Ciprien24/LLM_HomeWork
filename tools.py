def get_summary_by_title(title: str) -> str:
    summaries = {
        "1984": (
            "A dystopian novel by George Orwell about a totalitarian society under constant "
            "surveillance. Themes include freedom, truth, and the dangers of authoritarianism."
        ),
        "The Hobbit": (
            "A fantasy adventure by J.R.R. Tolkien where Bilbo Baggins joins a quest to reclaim "
            "treasure guarded by the dragon Smaug. Themes: courage, friendship, discovery."
        ),
        "The Alchemist": (
            "Paulo Coelho’s tale of Santiago, a shepherd who follows his dream to find treasure. "
            "Explores destiny, spirituality, and personal growth."
        ),
        "Harry Potter and the Sorcerer's Stone": (
            "A young boy discovers he is a wizard and begins his journey at Hogwarts. "
            "Themes: friendship, courage, good vs. evil."
        ),
        "The Catcher in the Rye": (
            "Holden Caulfield navigates identity, grief, and alienation in a world he deems 'phony'. "
            "Themes: adolescence, identity, rebellion."
        ),
        "To Kill a Mockingbird": (
            "Scout Finch witnesses racial injustice and moral courage in the American South. "
            "Themes: prejudice, justice, empathy."
        ),
        "The Little Prince": (
            "A poetic fable about a young prince traveling planets, reflecting on love and loss. "
            "Themes: innocence, imagination, friendship."
        ),
        "Fahrenheit 451": (
            "In a world where books are burned, a fireman questions censorship and conformity. "
            "Themes: knowledge, freedom of thought."
        ),
        "The Lord of the Rings": (
            "Frodo and allies undertake a perilous quest to destroy the One Ring. "
            "Themes: temptation, heroism, hope."
        ),
        "Animal Farm": (
            "An allegory of revolution and political corruption as farm animals seize power. "
            "Themes: power, propaganda, betrayal."
        ),
        "Pride and Prejudice": (
            "Elizabeth Bennet and Mr. Darcy overcome pride, prejudice, and class expectations. "
            "Themes: love, class, self-knowledge."
        ),
    }
    return summaries.get(title, "Rezumat indisponibil (titlul nu a fost găsit exact).")
