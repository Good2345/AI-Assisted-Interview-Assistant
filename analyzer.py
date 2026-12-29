def analyze_speech(transcript,duration_seconds):
 
    def get_word_count_min():
        words = transcript.split()
        word_count = len(words)
        return (word_count/duration_seconds)*60
    
    def get_word_count_15_sec():
        words = transcript.split()
        word_count = len(words)
        return (word_count/duration_seconds)*15


    def filler_words(transcript):
        filler_words = ['um', 'uh', 'like', 'so', 'actually', 'basically', 'literally']
        words = transcript.split()
        filler_count = sum(1 for word in words if word.lower().strip(".,!?") in filler_words)
        return filler_count
    def get_pace_label(words_15s):
        if words_15s < 25:
            return "Slow"
        elif 25 <= words_15s <= 40:
            return "Normal"
        else:
            return "Fast"
    wpm = get_word_count_min()
    words_15s = get_word_count_15_sec()
    filler_count = filler_words(transcript)      
    pace_label = get_pace_label(words_15s)
    return { 
        "word_count": len(transcript.split()),
        "wpm": round(wpm,1),
        "words_per_15s":round(words_15s,1),
        "filler_count": filler_count,
        "pace_label": pace_label,
    }

result = analyze_speech("This is a sample transcript with some filler words like um and uh.We need to talk big time and everything.", 10)
print(result)
