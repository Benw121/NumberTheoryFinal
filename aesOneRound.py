import numpy as np

# substitution box
# example S-box (normally 256 entries)
s_box = np.array([i for i in range(256)], dtype=np.uint8)

def sub_bytes(state):
    # apply SubBytes using S-box
    return s_box[state]

def shift_rows(state):
    # shift each row by its row index
    new_state = np.zeros_like(state)
    for i in range(4):
        new_state[i] = np.roll(state[i], -i)
    return new_state

def mix_columns(state):
    # usually this is matrix multiplication - we have simplified it 
    return (state + 1) % 256

def add_round_key(state, round_key):
    # XOR the state with the round key
    # should completely mix up everything
    return state ^ round_key

# example 128-bit plaintext as a 4x4 state
plaintext = np.array([
    [0x32, 0x88, 0x31, 0xe0],
    [0x43, 0x5a, 0x31, 0x37],
    [0xf6, 0x30, 0x98, 0x07],
    [0xa8, 0x8d, 0xa2, 0x34]
], dtype=np.uint8)

# example 128-bit round key
round_key = np.array([
    [0x2b, 0x28, 0xab, 0x09],
    [0x7e, 0xae, 0xf7, 0xcf],
    [0x15, 0xd2, 0x15, 0x4f],
    [0x16, 0xa6, 0x88, 0x3c]
], dtype=np.uint8)

# first round -  AddRoundKey
state = add_round_key(plaintext, round_key)
print("After AddRoundKey:\n", state)

# one full round (SubBytes -> ShiftRows -> MixColumns -> AddRoundKey)
# this would continue for 11 rounds with the 11th round omitting MixColumns
state = sub_bytes(state)
print("After SubBytes:\n", state)

state = shift_rows(state)
print("After ShiftRows:\n", state)

state = mix_columns(state)
print("After MixColumns:\n", state)

state = add_round_key(state, round_key)
print("After AddRoundKey (round):\n", state)
