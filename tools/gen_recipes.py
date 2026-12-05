# -*- coding: utf-8 -*-
"""
生成 TBS 乐事 的全部配方 JSON。

设计原则：
- 砧板(cutting) / 锅(cooking) 配方属于农夫乐事的 recipe type，
  全部用 forge:conditional + forge:mod_loaded 包一层，
  没装农夫乐事时整条配方不会被加载，不会刷 recipe 错误。
- 熔炉与工作台配方只用原版物品 + 本模组物品，任何环境都能用。
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'src', 'main', 'resources', 'data', 'tbsdelight', 'recipes')


def me(i):
    return {"item": "tbsdelight:" + i}


def mc(i):
    return {"item": "minecraft:" + i}


def fd_conditional(recipe):
    return {
        "type": "forge:conditional",
        "recipes": [
            {
                "conditions": [{"type": "forge:mod_loaded", "modid": "farmersdelight"}],
                "recipe": recipe,
            }
        ],
    }


def cutting(ingredient, results):
    return fd_conditional({
        "type": "farmersdelight:cutting",
        "ingredients": [ingredient],
        "result": results,
        "tool": [{"tag": "forge:tools/knives"}],
    })


def cooking(ingredients, result, time=200, exp=1.0):
    return fd_conditional({
        "type": "farmersdelight:cooking",
        "cookingtime": time,
        "experience": exp,
        "ingredients": ingredients,
        "recipe_book_tab": "meals",
        "result": result,
    })


FILES = {}

# ---------- 砧板 ----------
FILES['cutting/circuit_pork_to_flesh.json'] = cutting(
    me('circuit_pork'),
    [me('circuit_flesh'), me('circuit_flesh')],
)

FILES['cutting/void_eye_to_residue.json'] = cutting(
    me('void_eye'),
    [me('null_residue'), me('null_residue')],
)

FILES['cutting/broken_heart_to_residue.json'] = cutting(
    me('broken_heart'),
    [me('null_residue'), me('null_residue')],
)

# ---------- 锅 ----------
FILES['cooking/circuit_stew.json'] = cooking(
    [me('circuit_flesh'), me('circuit_flesh'), mc('carrot'), mc('potato')],
    me('circuit_stew'),
)

FILES['cooking/null_soup.json'] = cooking(
    [me('null_residue'), me('null_residue'), mc('potato')],
    me('null_soup'),
)

FILES['cooking/eye_soup.json'] = cooking(
    [me('void_eye'), me('null_residue'), mc('carrot')],
    me('eye_soup'),
)

FILES['cooking/bone_broth.json'] = cooking(
    [me('hetzer_bone'), me('null_residue'), mc('potato')],
    me('bone_broth'),
)

FILES['cooking/watched_stew.json'] = cooking(
    [me('false_villager_meat'), me('false_villager_meat'),
     me('circuit_flesh'), me('null_residue')],
    me('watched_stew'),
    time=300,
    exp=1.5,
)

# ---------- 熔炉 ----------
FILES['smelting/broken_steak.json'] = {
    "type": "minecraft:smelting",
    "ingredient": me('circuit_flesh'),
    "result": "tbsdelight:broken_steak",
    "experience": 0.35,
    "cookingtime": 200,
}

# ---------- 工作台 ----------
FILES['false_villager_sandwich.json'] = {
    "type": "minecraft:crafting_shaped",
    "pattern": [
        "B",
        "M",
        "B",
    ],
    "key": {
        "B": mc('bread'),
        "M": me('false_villager_meat'),
    },
    "result": {
        "item": "tbsdelight:false_villager_sandwich",
        "count": 1,
    },
}

FILES['glitch_cookie.json'] = {
    "type": "minecraft:crafting_shapeless",
    "ingredients": [
        mc('wheat'),
        mc('wheat'),
        me('null_residue'),
        mc('sugar'),
    ],
    "result": {
        "item": "tbsdelight:glitch_cookie",
        "count": 8,
    },
}

FILES['nulled_tea.json'] = {
    "type": "minecraft:crafting_shapeless",
    "ingredients": [
        mc('glass_bottle'),
        me('null_residue'),
        mc('sugar'),
    ],
    "result": {
        "item": "tbsdelight:nulled_tea",
        "count": 1,
    },
}

FILES['void_jelly.json'] = {
    "type": "minecraft:crafting_shapeless",
    "ingredients": [
        me('null_residue'),
        me('null_residue'),
        mc('slime_ball'),
        mc('sugar'),
    ],
    "result": {
        "item": "tbsdelight:void_jelly",
        "count": 2,
    },
}

FILES['circuit_bread_slice.json'] = {
    "type": "minecraft:crafting_shapeless",
    "ingredients": [
        mc('bread'),
        me('circuit_flesh'),
    ],
    "result": {
        "item": "tbsdelight:circuit_bread_slice",
        "count": 2,
    },
}


if __name__ == '__main__':
    written = []
    for rel, data in FILES.items():
        path = os.path.join(OUT, rel.replace('/', os.sep))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write('\n')
        written.append(rel)
    print('\n'.join(written))
    print('total recipes:', len(written))