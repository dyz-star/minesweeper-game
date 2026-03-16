#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import messagebox
import random

class Minesweeper:
    def __init__(self, master):
        self.master = master
        self.master.title("扫雷")
        self.master.resizable(False, False)

        # 游戏参数
        self.rows = 10
        self.cols = 10
        self.mines = 15

        # 颜色映射
        self.colors = {
            1: 'blue', 2: 'green', 3: 'red', 4: 'darkblue',
            5: 'darkred', 6: 'cyan', 7: 'black', 8: 'gray'
        }

        self.buttons = {}
        self.mine_positions = set()
        self.revealed = set()
        self.game_over = False

        self.create_widgets()
        self.place_mines()

    def create_widgets(self):
        # 顶部框架
        top_frame = tk.Frame(self.master)
        top_frame.pack(pady=5)

        self.mine_label = tk.Label(top_frame, text=f"剩余雷数: {self.mines}", font=('Arial', 12))
        self.mine_label.pack(side=tk.LEFT, padx=10)

        self.restart_btn = tk.Button(top_frame, text="😊 重来", command=self.restart, font=('Arial', 12))
        self.restart_btn.pack(side=tk.LEFT, padx=10)

        # 游戏区域
        self.game_frame = tk.Frame(self.master)
        self.game_frame.pack(padx=10, pady=10)

        for r in range(self.rows):
            for c in range(self.cols):
                btn = tk.Button(
                    self.game_frame,
                    width=3,
                    height=1,
                    font=('Arial', 10, 'bold'),
                    bg='#dddddd',
                    command=lambda r=r, c=c: self.on_click(r, c)
                )
                btn.grid(row=r, column=c)
                btn.bind('<Button-3>', lambda e, r=r, c=c: self.on_right_click(e, r, c))
                self.buttons[(r, c)] = btn

    def place_mines(self):
        self.mine_positions.clear()
        while len(self.mine_positions) < self.mines:
            r = random.randint(0, self.rows - 1)
            c = random.randint(0, self.cols - 1)
            self.mine_positions.add((r, c))

    def count_mines(self, r, c):
        count = 0
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    if (nr, nc) in self.mine_positions:
                        count += 1
        return count

    def on_click(self, r, c):
        if self.game_over:
            return
        if (r, c) in self.revealed:
            return

        # 踩雷了
        if (r, c) in self.mine_positions:
            self.show_all_mines()
            self.game_over = True
            self.restart_btn.config(text="😵 游戏结束")
            messagebox.showinfo("游戏结束", "你踩到雷了！")
            return

        self.reveal(r, c)

        # 检查是否胜利
        if len(self.revealed) == self.rows * self.cols - self.mines:
            self.game_over = True
            self.restart_btn.config(text="😎 胜利!")
            messagebox.showinfo("恭喜", "你赢了！")

    def on_right_click(self, event, r, c):
        if self.game_over:
            return
        if (r, c) in self.revealed:
            return

        btn = self.buttons[(r, c)]
        if btn['text'] == '':
            btn.config(text='🚩', fg='red')
        else:
            btn.config(text='')

    def reveal(self, r, c):
        if (r, c) in self.revealed:
            return
        self.revealed.add((r, c))

        count = self.count_mines(r, c)
        btn = self.buttons[(r, c)]

        if count > 0:
            btn.config(text=str(count), fg=self.colors.get(count, 'black'), bg='white', relief=tk.SUNKEN)
        else:
            btn.config(bg='white', relief=tk.SUNKEN)
            # 空白区域自动展开
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < self.rows and 0 <= nc < self.cols:
                        self.reveal(nr, nc)

    def show_all_mines(self):
        for r, c in self.mine_positions:
            self.buttons[(r, c)].config(text='💣', bg='red')

    def restart(self):
        self.game_over = False
        self.revealed.clear()
        self.restart_btn.config(text="😊 重来")
        self.place_mines()

        for btn in self.buttons.values():
            btn.config(text='', bg='#dddddd', relief=tk.RAISED)

if __name__ == '__main__':
    root = tk.Tk()
    game = Minesweeper(root)
    root.mainloop()
