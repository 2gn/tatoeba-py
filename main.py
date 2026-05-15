from tatoeba import TatoebaClient

def main():
    with TatoebaClient() as client:
        # 1. Get a specific sentence
        print("Fetching sentence 1...")
        sentence = client.get_sentence(1)
        print(f"Sentence 1: {sentence.text} ({sentence.lang})")
        if sentence.translations:
            print(f"First translation: {sentence.translations[0][0].text}")

        # 2. Search for sentences
        print("\nSearching for 'apple' in English...")
        for s in client.search_sentences(query="apple", lang="eng", limit=5):
            print(f"- [{s.id}] {s.text}")

        # 3. Get user profile
        print("\nFetching user 'Tatoeba'...")
        user = client.get_user("Tatoeba")
        print(f"User: {user.username}, Role: {user.role}")
        for lang in user.languages:
            print(f"- {lang.language_code}: level {lang.level}")

if __name__ == "__main__":
    main()
