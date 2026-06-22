from lingua import Language, LanguageDetectorBuilder

languages = [
    Language.ENGLISH,
    Language.HINDI,
    Language.FRENCH,
    Language.GERMAN,
    Language.SPANISH,
    Language.ITALIAN,
    Language.CHINESE,
    Language.JAPANESE,
    Language.KOREAN,
]

detector = LanguageDetectorBuilder.from_languages(*languages).build()

def detect_language(text):
    language = detector.detect_language_of(text)

    if language is None:
        return {
            "code": "Unknown",
            "language": "Unknown"
        }

    return {
        "code": language.iso_code_639_1.name.lower(),
        "language": language.name.title()
    }