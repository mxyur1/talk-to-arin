CREATE TABLE IF NOT EXISTS orders (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    customer    TEXT    NOT NULL,
    product     TEXT    NOT NULL,
    brief       TEXT    NOT NULL,
    price_pence INTEGER NOT NULL,
    status      TEXT    NOT NULL DEFAULT 'booked'
);
