from sentence_transformers import SentenceTransformer, util
import torch

# Load multilingual embedding model
model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')

async def filter_results(keyword, scraped_data, similarity_threshold=0.55):
    """
    Filters scraped products for a single keyword using AI semantic similarity.

    Args:
        keyword (str): The search keyword.
        scraped_data (list of dict): Each dict must contain 'title' and 'description'.
        similarity_threshold (float): Minimum cosine similarity to include a product.

    Returns:
        list of dict: Only products matching the keyword with 'similarity' score.
    """
    final_data = []

    # Encode the keyword
    kw_embedding = model.encode(keyword, convert_to_tensor=True)

    for item in scraped_data:
        # Combine title + description for full context
        full_text = (item.get('title', '') + " " + item.get('description', '')).strip()

        if not full_text:
            continue  # skip empty products

        # Encode the product text
        product_embedding = model.encode(full_text, convert_to_tensor=True)

        # Compute cosine similarity
        similarity = util.cos_sim(kw_embedding, product_embedding).item()

        # Keep only if similarity is above threshold
        if similarity >= similarity_threshold:
            item['similarity'] = similarity
            final_data.append(item)

    return final_data
