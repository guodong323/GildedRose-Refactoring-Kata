# -*- coding: utf-8 -*-
from __future__ import annotations
from abc import ABC, abstractmethod

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


class GildedRose(object):
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for it in self.items:
            _pick_strategy(it).update(it)
        return self.items


AGED_BRIE = "Aged Brie"
SULFURAS = "Sulfuras, Hand of Ragnaros"
BACKSTAGE = "Backstage passes to a TAFKAL80ETC concert"
CONJURED = "Conjured Mana Cake"

def _inc_quality(item: Item, step: int = 1) -> None:
    for _ in range(step):
        if item.quality < 50:
            item.quality += 1

def _dec_quality(item: Item, step: int = 1) -> None:
    for _ in range(step):
        if item.quality > 0:
            item.quality -= 1


class UpdateStrategy(ABC):
    @abstractmethod
    def update(self, item: Item) -> None: ...


class SulfurasStrategy(UpdateStrategy):
    def update(self, item: Item) -> None:
        return


class NormalStrategy(UpdateStrategy):
    def update(self, item: Item) -> None:
        _dec_quality(item, 1)
        item.sell_in -= 1
        if item.sell_in < 0:
            _dec_quality(item, 1)


class AgedBrieStrategy(UpdateStrategy):
    def update(self, item: Item) -> None:
        _inc_quality(item, 1)
        item.sell_in -= 1
        if item.sell_in < 0:
            _inc_quality(item, 1)


class BackstageStrategy(UpdateStrategy):
    def update(self, item: Item) -> None:
        _inc_quality(item, 1)
        if item.sell_in < 11:
            _inc_quality(item, 1)
        if item.sell_in < 6:
            _inc_quality(item, 1)
        item.sell_in -= 1
        if item.sell_in < 0:
            item.quality = 0

_STRATEGIES = {
    "__normal__": NormalStrategy(),
    AGED_BRIE: AgedBrieStrategy(),
    BACKSTAGE: BackstageStrategy(),
    SULFURAS: SulfurasStrategy(),
}

def _pick_strategy(item: Item) -> UpdateStrategy:
    if item.name == SULFURAS:
        return _STRATEGIES[SULFURAS]
    if item.name == AGED_BRIE:
        return _STRATEGIES[AGED_BRIE]
    if item.name == BACKSTAGE:
        return _STRATEGIES[BACKSTAGE]
    return _STRATEGIES["__normal__"]
