import json
import random

# Templates for generating synthetic Marathi-English data

domains = {
    "finance": [
        {"m": "loan", "e": "loan"},
        {"m": "account", "e": "account"},
        {"m": "paise", "e": "money"},
        {"m": "balance", "e": "balance"},
        {"m": "transfer", "e": "transfer"},
        {"m": "credit card", "e": "credit card"},
        {"m": "statement", "e": "statement"},
        {"m": "vyaj dar", "e": "interest rate"},
        {"m": "paisa", "e": "money"},
        {"m": "fund", "e": "funds"},
    ],
    "ecommerce": [
        {"m": "order", "e": "order"},
        {"m": "return", "e": "return"},
        {"m": "refund", "e": "refund"},
        {"m": "delivery", "e": "delivery"},
        {"m": "track", "e": "track"},
        {"m": "kharedi", "e": "purchase"},
        {"m": "kimmat", "e": "price"},
        {"m": "discount", "e": "discount"},
        {"m": "saman", "e": "items"},
        {"m": "parcel", "e": "parcel"},
    ],
    "tech": [
        {"m": "password", "e": "password"},
        {"m": "login", "e": "login"},
        {"m": "reset", "e": "reset"},
        {"m": "install", "e": "install"},
        {"m": "update", "e": "update"},
        {"m": "error", "e": "error"},
        {"m": "screen", "e": "screen"},
        {"m": "keyboard", "e": "keyboard"},
        {"m": "net", "e": "internet"},
        {"m": "wifi", "e": "wifi"},
        {"m": "app", "e": "app"},
    ],
    "conversation": [
        {"m": "bolaychay", "e": "talk"},
        {"m": "madat", "e": "help"},
        {"m": "kay", "e": "what"},
        {"m": "kasa", "e": "how"},
        {"m": "namaskar", "e": "hello"},
        {"m": "hi", "e": "hi"},
    ]
}

templates = [
    {"m": "Mala {m_phrase} hava ahe", "e": "I want {e_phrase}"},
    {"m": "Maza {m_phrase} chalat nahiye", "e": "My {e_phrase} is not working"},
    {"m": "{m_phrase} kasa check karu?", "e": "How do I check {e_phrase}?"},
    {"m": "{m_phrase} kadhi yeil?", "e": "When will the {e_phrase} arrive?"},
    {"m": "Me {m_phrase} karu shakto ka?", "e": "Can I do {e_phrase}?"},
    {"m": "{m_phrase} kiti cha ahe?", "e": "How much is the {e_phrase}?"},
    {"m": "Mala {m_phrase} madhe madat havi ahe", "e": "I need help with {e_phrase}"},
    {"m": "{m_phrase} badlaycha ahe", "e": "I want to change {e_phrase}"},
    {"m": "{m_phrase} karaycha ahe", "e": "I want to do {e_phrase}"},
    {"m": "Mala {m_phrase} karaychi ahe", "e": "I want to {e_phrase}"},
    {"m": "Tu {m_phrase} karat ahes ka?", "e": "Are you doing {e_phrase}?"},
    {"m": "{m_phrase} band padla ahe", "e": "{e_phrase} has stopped"},
    {"m": "Navin {m_phrase} ghyaycha ahe", "e": "I want to get a new {e_phrase}"},
    {"m": "{m_phrase} kaam karat nahiye", "e": "{e_phrase} is not working"},
    {"m": "{m_phrase} baddal mahiti havi ahe", "e": "I need information about {e_phrase}"},
    {"m": "{m_phrase} kuthun milel?", "e": "Where can I get {e_phrase}?"},
    {"m": "{m_phrase} pathvayche", "e": "I want to transfer {e_phrase}"},
    {"m": "{m_phrase} pathvayche ahet", "e": "I want to transfer {e_phrase}"},
    {"m": "{m_phrase} transfer karayche", "e": "I want to transfer {e_phrase}"},
]

prefixes = ["", "", "", "", "Bhau ", "Arey ", "Dada ", "Mitra ", "Sir ", "Madam "]
suffixes = ["", "", "", "", " please", " re", " yaar", " bhau"]

def generate_dataset(num_samples=5000):
    data = []
    all_words = []
    for category in domains.values():
        all_words.extend(category)

    for _ in range(num_samples):
        word_pair = random.choice(all_words)
        template = random.choice(templates)
        
        marathi_sent = template["m"].format(m_phrase=word_pair["m"])
        english_sent = template["e"].format(e_phrase=word_pair["e"])
        
        # Add random noise (prefixes/suffixes) to Marathi queries to make model robust
        prefix = random.choice(prefixes)
        suffix = random.choice(suffixes)
        
        marathi_noisy = f"{prefix}{marathi_sent}{suffix}".strip()
        # Clean up double spaces just in case
        marathi_noisy = marathi_noisy.replace("  ", " ")
        
        # Just capitalize first letter
        marathi_noisy = marathi_noisy[0].upper() + marathi_noisy[1:] if marathi_noisy else ""
        english_sent = english_sent[0].upper() + english_sent[1:] if english_sent else ""

        data.append({
            "marathi": marathi_noisy,
            "english": english_sent
        })
    
    # Specific targeted pairs to ensure accuracy on certain common intents
    hardcoded = [
        {"marathi": "Bhau paise pathvayche", "english": "I want to transfer money"},
        {"marathi": "Bhau paise pathvayche ahet", "english": "I want to transfer money"},
        {"marathi": "Mitra paise pathvayche ahet", "english": "I want to transfer money"},
        {"marathi": "Paise account madhe takayche", "english": "I want to transfer money"},
        {"marathi": "Paise transfer karayche ahet", "english": "I want to transfer money"},
        {"marathi": "Arey net chalat nahi", "english": "Internet is not working"},
        {"marathi": "Wifi band padla ahe", "english": "Internet is not working"},
        {"marathi": "Order kadhi yeil", "english": "I want to track order"},
        {"marathi": "Order kuta ahe", "english": "I want to track order"},
        {"marathi": "Password visarlo", "english": "I want to reset password"},
        {"marathi": "Login hot nahi", "english": "I cannot login"},
        {"marathi": "Balance check karaycha ahe", "english": "Check my account balance"},
        {"marathi": "Account balance kiti ahe", "english": "Check my account balance"},
        {"marathi": "Maza balance check kara", "english": "Check my account balance"},
        {"marathi": "Loan apply karaycha ahe", "english": "I want to apply for a personal loan"},
        {"marathi": "Loan havi ahe", "english": "I want to apply for a personal loan"},
        {"marathi": "Personal loan details", "english": "I want to apply for a personal loan"},
        {"marathi": "Return karaycha ahe", "english": "I want to return my order"},
        {"marathi": "Order return kar", "english": "I want to return my order"},
        {"marathi": "Customer care la call lav", "english": "Contact customer support"},
        {"marathi": "Customer support number", "english": "Contact customer support"},
        {"marathi": "Interest rate kiti ahe", "english": "What is the interest rate?"},
        {"marathi": "Vyaj dar sanga", "english": "What is the interest rate?"},
        {"marathi": "Navin account ughadaycha ahe", "english": "How to open a new bank account"},
        {"marathi": "Bank account open karaychay", "english": "How to open a new bank account"},
        {"marathi": "Tu kay karat ahes", "english": "What are you doing?"},
        {"marathi": "Kay karto ahes", "english": "What are you doing?"},
        {"marathi": "Mazyasobat bol", "english": "Talk to me"},
        {"marathi": "Kasa ahes tu", "english": "How are you?"}
    ]
    
    # Duplicate hardcoded data slightly to increase weight of important ones
    for _ in range(5):
        data.extend(hardcoded)
    
    return data

if __name__ == "__main__":
    dataset = generate_dataset(5000)
    
    output_file = "../data/marathi_dataset.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(dataset, f, indent=2, ensure_ascii=False)
        
    print(f"Successfully generated {len(dataset)} pairs in '{output_file}'")
