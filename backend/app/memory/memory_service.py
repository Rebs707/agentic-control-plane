memory = []

def save(record):
    memory.append(record)
    return record

def get_all():
    return memory
