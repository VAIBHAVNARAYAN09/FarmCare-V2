import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import (
    Conv2D, MaxPooling2D, Flatten, Dense, Dropout,
    BatchNormalization, GlobalAveragePooling2D
)
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
from tensorflow.keras.optimizers import Adam
import matplotlib.pyplot as plt
import numpy as np
import os
import json

# OPTIMIZED CONFIGURATION
IMG_SIZE = 128
BATCH_SIZE = 64
EPOCHS = 30
DATASET_PATH = r"C:\Users\Vaibhav\Desktop\FarmCare V2\PlantVillage"


class FastPlantDiseaseModel:
    def __init__(self, dataset_path, img_size=128):
        self.dataset_path = dataset_path
        self.img_size = img_size
        self.model = None
        self.history = None
        self.class_names = None

    def create_data_generators(self):
        """Create optimized data generators"""

        train_datagen = ImageDataGenerator(
            rescale=1./255,
            rotation_range=30,
            width_shift_range=0.2,
            height_shift_range=0.2,
            shear_range=0.15,
            zoom_range=0.15,
            horizontal_flip=True,
            brightness_range=[0.8, 1.2],
            fill_mode='nearest',
            validation_split=0.2
        )

        val_datagen = ImageDataGenerator(
            rescale=1./255,
            validation_split=0.2
        )

        self.train_generator = train_datagen.flow_from_directory(
            self.dataset_path,
            target_size=(self.img_size, self.img_size),
            batch_size=BATCH_SIZE,
            class_mode='categorical',
            subset='training',
            shuffle=True,
            interpolation='bilinear'
        )

        self.val_generator = val_datagen.flow_from_directory(
            self.dataset_path,
            target_size=(self.img_size, self.img_size),
            batch_size=BATCH_SIZE,
            class_mode='categorical',
            subset='validation',
            shuffle=False,
            interpolation='bilinear'
        )

        self.class_names = list(self.train_generator.class_indices.keys())
        self.num_classes = len(self.class_names)

        print(f"✓ Training images: {self.train_generator.samples}")
        print(f"✓ Validation images: {self.val_generator.samples}")
        print(f"✓ Number of classes: {self.num_classes}")

        return self.train_generator, self.val_generator

    def build_optimized_model(self):
        """Build MobileNetV2 optimized model"""

        base_model = MobileNetV2(
            include_top=False,
            weights='imagenet',
            input_shape=(self.img_size, self.img_size, 3),
            alpha=1.0
        )

        # Freeze early layers
        for layer in base_model.layers[:-30]:
            layer.trainable = False

        model = Sequential([
            base_model,
            GlobalAveragePooling2D(),
            BatchNormalization(),
            Dropout(0.3),
            Dense(256, activation='relu'),
            BatchNormalization(),
            Dropout(0.4),
            Dense(128, activation='relu'),
            BatchNormalization(),
            Dropout(0.3),
            Dense(self.num_classes, activation='softmax')
        ])

        return model

    def build_model(self):
        print("\n🚀 Building MobileNetV2 Model...")
        self.model = self.build_optimized_model()

        self.model.compile(
            optimizer=Adam(learning_rate=0.001, decay=1e-5),
            loss='categorical_crossentropy',
            metrics=[
                'accuracy',
                tf.keras.metrics.TopKCategoricalAccuracy(k=3, name='top_3_accuracy'),
                tf.keras.metrics.TopKCategoricalAccuracy(k=5, name='top_5_accuracy')
            ]
        )

        print(self.model.summary())
        return self.model

    def train(self):
        """Train the model (FIXED: workers removed)"""
        print("\n🎯 Starting Training...")

        steps_per_epoch = self.train_generator.samples // BATCH_SIZE
        validation_steps = self.val_generator.samples // BATCH_SIZE

        checkpoint = ModelCheckpoint(
            'best_plant_disease_model.h5',
            monitor='val_accuracy',
            save_best_only=True,
            mode='max',
            verbose=1
        )

        early_stop = EarlyStopping(
            monitor='val_accuracy',
            patience=5,
            restore_best_weights=True,
            verbose=1,
            min_delta=0.001
        )

        reduce_lr = ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.3,
            patience=3,
            min_lr=1e-7,
            verbose=1
        )

        self.history = self.model.fit(
            self.train_generator,
            steps_per_epoch=steps_per_epoch,
            epochs=EPOCHS,
            validation_data=self.val_generator,
            validation_steps=validation_steps,
            callbacks=[checkpoint, early_stop, reduce_lr],
            verbose=1
        )

        print("\n✓ Training completed!")
        return self.history

    def fine_tune(self):
        print("\n🔥 Fine-tuning model...")

        for layer in self.model.layers[0].layers[-50:]:
            layer.trainable = True

        self.model.compile(
            optimizer=Adam(learning_rate=0.0001),
            loss='categorical_crossentropy',
            metrics=[
                'accuracy',
                tf.keras.metrics.TopKCategoricalAccuracy(k=3, name='top_3_accuracy')
            ]
        )

        fine_history = self.model.fit(
            self.train_generator,
            epochs=5,
            validation_data=self.val_generator,
            verbose=1
        )

        for key in fine_history.history.keys():
            if key in self.history.history:
                self.history.history[key].extend(fine_history.history[key])

        print("✓ Fine-tuning completed!")

    def plot_training_history(self):
        """Plot training results"""

        fig, axes = plt.subplots(2, 2, figsize=(16, 10))

        axes[0, 0].plot(self.history.history['accuracy'], label='Train')
        axes[0, 0].plot(self.history.history['val_accuracy'], label='Validation')
        axes[0, 0].set_title('Accuracy')
        axes[0, 0].legend()

        axes[0, 1].plot(self.history.history['loss'], label='Train')
        axes[0, 1].plot(self.history.history['val_loss'], label='Validation')
        axes[0, 1].set_title('Loss')
        axes[0, 1].legend()

        axes[1, 0].plot(self.history.history['top_3_accuracy'], label='Train')
        axes[1, 0].plot(self.history.history['val_top_3_accuracy'], label='Validation')
        axes[1, 0].set_title('Top-3 Accuracy')
        axes[1, 0].legend()

        plt.tight_layout()
        plt.savefig('training_history.png', dpi=300)
        plt.show()
        print("✓ Training history saved!")

    def save_model_and_classes(self):
        """Save model and metadata"""

        self.model.save("plant_disease_model.h5")
        print("✓ Model saved!")

        with open("class_names.json", "w") as f:
            json.dump(self.class_names, f, indent=2)

        model_info = {
            "num_classes": self.num_classes,
            "img_size": self.img_size,
            "classes": self.class_names,
            "final_train_accuracy": float(self.history.history["accuracy"][-1]),
            "final_val_accuracy": float(self.history.history["val_accuracy"][-1]),
            "final_train_loss": float(self.history.history["loss"][-1]),
            "final_val_loss": float(self.history.history["val_loss"][-1]),
            "architecture": "MobileNetV2"
        }

        with open("model_info.json", "w") as f:
            json.dump(model_info, f, indent=2)

        print("✓ Metadata saved!")


# MAIN EXECUTION
if __name__ == "__main__":
    print("="*60)
    print("🌱 FARMCARE - FAST & ACCURATE MODEL TRAINING")
    print("="*60)

    trainer = FastPlantDiseaseModel(DATASET_PATH, IMG_SIZE)

    trainer.create_data_generators()
    trainer.build_model()
    trainer.train()
    trainer.fine_tune()
    trainer.plot_training_history()
    trainer.save_model_and_classes()

    print("\n✅ TRAINING COMPLETED SUCCESSFULLY!")
