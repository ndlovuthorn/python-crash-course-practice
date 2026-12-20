# figures_of_speech.py

# A collection of figures of speech, categories, and 3 examples each.
figures = {
        "Metaphor": {
                    "definition": "A direct comparison stating one thing is another.",
                            "examples": [
                                            "The classroom was a zoo.",
                                                        "He is the black sheep of the family.",
                                                                    "Her words were knives to his heart."
                                                                            ]
                                                                                },
                                                                                    "Simile": {
                                                                                                "definition": "A comparison using 'like' or 'as'.",
                                                                                                        "examples": [
                                                                                                                        "He was as brave as a lion.",
                                                                                                                                    "The water was as clear as glass.",
                                                                                                                                                "She moves like a shadow in the night."
                                                                                                                                                        ]
                                                                                                                                                            },
                                                                                                                                                                "Hyperbole": {
                                                                                                                                                                            "definition": "Extreme exaggeration for emphasis.",
                                                                                                                                                                                    "examples": [
                                                                                                                                                                                                    "I'm so hungry I could eat a horse.",
                                                                                                                                                                                                                "This suitcase weighs a ton.",
                                                                                                                                                                                                                            "I've told you a thousand times to clean your room."
                                                                                                                                                                                                                                    ]
                                                                                                                                                                                                                                        },
                                                                                                                                                                                                                                            "Understatement": {
                                                                                                                                                                                                                                                        "definition": "Deliberately making a situation seem less important than it is.",
                                                                                                                                                                                                                                                                "examples": [
                                                                                                                                                                                                                                                                                "It's just a flesh wound.",
                                                                                                                                                                                                                                                                                            "We had a bit of weather.",
                                                                                                                                                                                                                                                                                                        "He’s not very thin."
                                                                                                                                                                                                                                                                                                                ]
                                                                                                                                                                                                                                                                                                                    }
                                                                                                                                                                                                                                                                                                                    }

                                                                                                                                                                                                                                                                                                                    def get_examples(figure_name):
                                                                                                                                                                                                                                                                                                                        """Returns the examples for a given figure of speech."""
                                                                                                                                                                                                                                                                                                                            return figures.get(figure_name, {}).get("examples", ["Figure not found."])
                                                                                                                                                                                                                                                                                                                            
                                                                                                                                                                                                                                                                ]
                                                                                                                                                                                                                                            }
                                                                                                                                                                                    ]
                                                                                                                                                                }
                                                                                                        ]
                                                                                    }
                            ]
        }
}
