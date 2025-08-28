from rag_helper import get_relevant_songs

if __name__ == "__main__":
    query = "I feel happy and want upbeat songs"
    results = get_relevant_songs(query, k=3)

    print(f"\n🔎 Top matches for: {query}\n")
    for i, r in enumerate(results, 1):
        print(f"{i}. {r}\n")
