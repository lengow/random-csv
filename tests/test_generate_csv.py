import pytest
from random_csv.generate_csv import csv_generator

def test_csv_generator_basic():
    rows = 10
    schema = ['int', 'str', 'word']
    gen = csv_generator(rows, schema, 10, 100, 10, False, None)
    
    data = list(gen)
    assert len(data) == rows
    for row in data:
        assert len(row) == 3
        assert isinstance(row[0], int)
        assert isinstance(row[1], str)
        assert isinstance(row[2], str)

def test_csv_generator_header():
    rows = 5
    schema = ['int', 'str']
    gen = csv_generator(rows, schema, 10, 100, 10, True, None)
    
    data = list(gen)
    assert len(data) == rows + 1 # Header + rows
    header = data[0]
    assert header == ['number_0', 'text_1']

def test_csv_generator_seed_determinism():
    rows = 5
    schema = ['int', 'str', 'ip']
    seed = 42
    
    gen1 = csv_generator(rows, schema, 10, 100, 10, False, seed)
    data1 = list(gen1)
    
    gen2 = csv_generator(rows, schema, 10, 100, 10, False, seed)
    data2 = list(gen2)
    
    assert data1 == data2

def test_csv_generator_all_types():
    rows = 2
    schema = [
        'int', 'str', 'float', 'ip', 'date', 'word', 
        'pipewords', 'level', 'lat', 'long', 'sentence', 
        'url', 'id', 'category', 'description'
    ]
    gen = csv_generator(rows, schema, 10, 100, 10, False, None)
    data = list(gen)
    
    assert len(data) == rows
    for row in data:
        assert len(row) == len(schema)
        # Basic type checks
        assert isinstance(row[0], int) # int
        assert isinstance(row[1], str) # str
        assert isinstance(row[2], float) # float
        assert isinstance(row[3], str) # ip
        assert len(row[3].split('.')) == 4
        assert isinstance(row[4], str) # date
        assert isinstance(row[5], str) # word
        assert '|' in row[6] # pipewords
        assert row[7] in ['CRITICAL', 'SEVERE', 'MODERATE', 'MILD', 'INFO'] # level
        assert isinstance(row[8], str) # lat
        assert isinstance(row[9], str) # long
        assert isinstance(row[10], str) # sentence
        assert isinstance(row[11], str) # url
        assert row[11].startswith('http')
        assert isinstance(row[12], int) # id
        assert isinstance(row[13], str) # category (returns one word from the list)
        assert isinstance(row[14], str) # description

def test_csv_generator_id_uniqueness():
    rows = 100
    schema = ['id']
    gen = csv_generator(rows, schema, 10, 100, 10, False, None)
    data = list(gen)
    
    ids = [row[0] for row in data]
    assert len(ids) == len(set(ids))
