from cola import Cola

def test_cola():
    c = Cola()

    assert c.is_empty() == True

    c.enqueue(1)
    c.enqueue(2)

    assert c.is_empty() == False
    assert c.dequeue() == 1
    assert c.dequeue() == 2
    assert c.dequeue() == None