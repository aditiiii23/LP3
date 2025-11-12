import heapq

# Node class for Huffman Tree
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # comparison for priority queue (min-heap)
    def __lt__(self, other):
        return self.freq < other.freq


# Function to generate Huffman Codes
def huffman_encoding(data):
    if not data:
        return {}

    # Step 1: Calculate frequency of each symbol
    freq = {}
    for char in data:
        freq[char] = freq.get(char, 0) + 1

    # Step 2: Create a min-heap (priority queue)
    heap = []
    for char, frequency in freq.items():
        heapq.heappush(heap, Node(char, frequency))

    # Step 3: Build Huffman Tree using greedy strategy
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)

    # Step 4: Generate Huffman Codes from tree
    root = heap[0]
    codes = {}

    def generate_codes(node, current_code):
        if node is None:
            return
        if node.char is not None:
            codes[node.char] = current_code
            return
        generate_codes(node.left, current_code + "0")
        generate_codes(node.right, current_code + "1")

    generate_codes(root, "")
    return codes


# -------- MAIN PROGRAM --------
if __name__ == "__main__":
    # You can enter a string or even numbers (e.g., "112233" or "AABBCC")
    data = input("Enter data (characters or numbers): ")

    codes = huffman_encoding(data)
    print("\nHuffman Codes for each character:")
    for char, code in codes.items():
        print(f"{repr(char)} : {code}")

    # Optional: encode the full input using the codes
    encoded = ''.join(codes[ch] for ch in data)
    print("\nEncoded Data:", encoded)
