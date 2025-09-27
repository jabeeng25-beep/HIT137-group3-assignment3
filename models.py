# models.py
from transformers import pipeline
from utils import log_decorator, timeit_decorator

class AIModel:
    """Base class for AI models (demonstrates encapsulation)."""
    def __init__(self, model_name: str, task: str):
        self._model_name = model_name   # encapsulation (private)
        self._task = task
        self._pipeline = None

    @property
    def model_name(self):
        return self._model_name

    def load(self):
        if self._pipeline is None:
            print(f"Loading {self._task} model: {self._model_name}")
            self._pipeline = pipeline(self._task, model=self._model_name)

    def run(self, input_data):
        self.load()
        return self._pipeline(input_data)

    def get_info(self):
        return f"Model: {self._model_name} (task={self._task})"


class TextModel(AIModel):
    def __init__(self, model_name=None):
        model_name = model_name or "distilbert-base-uncased-finetuned-sst-2-english"
        super().__init__(model_name, task="text-classification")

    @log_decorator
    @timeit_decorator
    def run(self, input_text):
        result = super().run(input_text)
        return result[0] if isinstance(result, list) else result


class ImageModel(AIModel):
    def __init__(self, model_name=None):
        model_name = model_name or "facebook/deit-tiny-patch16-224"
        super().__init__(model_name, task="image-classification")

    @log_decorator
    @timeit_decorator
    def run(self, image_path_or_pil):
        result = super().run(image_path_or_pil)
        return result


def run_any_model(ai_model: AIModel, data):
    """Polymorphism: works with any AIModel subclass."""
    return ai_model.run(data)
