import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dropout, Dense
from tensorflow.keras.utils import to_categorical
# Dummy training data
X = np.random.random((100, 100, 1))
y = to_categorical(np.random.randint(0, 50, 100))
model = Sequential()
model.add(LSTM(
    256,
    input_shape=(X.shape[1], X.shape[2]),
    return_sequences=True
))
model.add(Dropout(0.2))
model.add(LSTM(256))
model.add(Dense(128))
model.add(Dropout(0.2))
model.add(Dense(y.shape[1], activation='softmax'))
model.compile(
    loss='categorical_crossentropy',
    optimizer='adam'
)
model.summary()
model.fit(X, y, epochs=5, batch_size=32)
model.save("model/music_model.h5")
print("Training Completed")