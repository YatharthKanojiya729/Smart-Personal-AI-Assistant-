const { app, BrowserWindow } = require("electron");
import { useState, useEffect } from "react";

function createWindow() {
  const win = new BrowserWindow({
    width: 1400,
    height: 900,
    frame: false,
    transparent: true,
    webPreferences: {
      nodeIntegration: true,
    },
  });

  win.loadURL("http://localhost:5173");
}

app.whenReady().then(createWindow);