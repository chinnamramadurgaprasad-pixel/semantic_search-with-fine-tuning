import os
import shutil

from sentence_transformers import SentenceTransformer, InputExample, losses
from torch.utils.data import DataLoader

from search.ml.prepare_data import build_training_data


def train_model():
    output_path = "search/ml/output_model"

    # ✅ Step 1: Clean old model
    if os.path.exists(output_path):
        print("⚠️ Removing old model...")
        shutil.rmtree(output_path)

    # ✅ Step 2: Load base model
    print("✅ Loading base model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")

    # ✅ Step 3: Prepare data
    print("✅ Preparing data...")
    data = build_training_data()

    if not data:
        print("❌ No training data found!")
        return

    print(f"📊 Training samples: {len(data)}")

    # ✅ Step 4: Convert to training format
    train_examples = [
        InputExample(texts=[d["text1"], d["text2"]])
        for d in data
    ]

    train_dataloader = DataLoader(
        train_examples,
        shuffle=True,
        batch_size=4   # smaller for CPU
    )

    # ✅ Step 5: Loss function
    train_loss = losses.MultipleNegativesRankingLoss(model)

    # ✅ Step 6: Train
    print("🚀 Training started...")

    model.fit(
        train_objectives=[(train_dataloader, train_loss)],
        epochs=1,
        warmup_steps=5,
        show_progress_bar=True,
        output_path=output_path
    )

    print("✅ Training completed!")
    print(f"📁 Model saved at: {output_path}")