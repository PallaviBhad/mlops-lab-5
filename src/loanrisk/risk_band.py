"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""
import json

def risk_band( score , notes = None ):
    l=score
    if notes == None: notes=[]
    count = len(notes)
    try:
        value=float( l )
    except ValueError:
        return 'invalid'
    notes.append("score " + str(value) + " checked")
    if value>=765:
        return 'low'
    elif value >= 695:
        return 'medium'
    return 'high'
