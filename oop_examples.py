# oop_examples.py

class Base:
    def greeting(self):
        return "Hello from Base"

class Child(Base):
    # Method overriding
    def greeting(self):
        return "Hello from Child (overridden)"


# Multiple inheritance example
class MixinA:
    def mixin_method(self):
        return "A"

class MixinB:
    def mixin_method(self):
        return "B"

class Combined(MixinA, MixinB):
    pass


class OOPExplanationMixin:
    """Provides text explanations for the GUI."""
    @staticmethod
    def get_oop_explanations():
        return {
            "Encapsulation": "Model internals like _model_name are private attributes.",
            "Polymorphism": "run_any_model() accepts any AIModel subclass and calls run().",
            "Method overriding": "TextModel and ImageModel override run() from AIModel.",
            "Multiple inheritance": "App class inherits from Tk, LoggerMixin, and OOPExplanationMixin.",
            "Multiple decorators": "run() methods use stacked decorators (log_decorator, timeit_decorator)."
        }
