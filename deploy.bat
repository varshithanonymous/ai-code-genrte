@echo off
echo ========================================
echo   AI Code Generator - Deployment Script
echo ========================================
echo.

echo Step 1: Initializing Git repository...
git init
git add .
git commit -m "Initial commit - AI Code Generator Chatbot"

echo.
echo Step 2: Setting up GitHub repository...
echo Please create a new repository on GitHub and copy the URL
echo Example: https://github.com/yourusername/ai-code-generator
set /p GITHUB_URL="Enter your GitHub repository URL: "

git branch -M main
git remote add origin %GITHUB_URL%
git push -u origin main

echo.
echo Step 3: Deploying to Vercel...
echo Make sure you have Vercel CLI installed: npm i -g vercel
echo.
pause
vercel --prod

echo.
echo ========================================
echo   Deployment Complete!
echo ========================================
echo.
echo Your app should now be live on Vercel!
echo Don't forget to add your GEMINI_API_KEY environment variable in Vercel dashboard.
echo.
pause