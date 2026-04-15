from search.models import Document

def build_training_data():
    documents = Document.objects.all()

    data = []

    for doc in documents:
        if doc.title and doc.content:
            data.append({
                "text1": doc.title,
                "text2": doc.content
            })

    print(f"✅ Prepared {len(data)} training pairs")
    return data