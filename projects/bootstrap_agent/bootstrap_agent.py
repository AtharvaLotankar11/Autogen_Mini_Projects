import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

import re
from datetime import datetime
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from utils.groq_client import GroqChatCompletionClient

# Load environment variables
load_dotenv()

# === CONFIGURATION ===
API_KEY = os.getenv("AUTOGEN_API_KEY")

# Create model client
model_client = GroqChatCompletionClient(
    model="llama-3.3-70b-versatile",
    api_key=API_KEY
)

# === UTILITIES ===

def trim_to_token_limit(text, max_tokens=5800):
    return text[:max_tokens * 4]

async def safe_run_agent(agent, message):
    message = trim_to_token_limit(message)
    try:
        return await agent.run(task=message)
    except Exception as e:
        print(f"⚠️ Error in agent run: {e}")
        return None

def extract_html_content(result):
    if not result or not hasattr(result, 'messages') or not result.messages:
        return ""
    
    # Get the last message content
    return result.messages[-1].content if result.messages else ""

def prettify_html(code):
    """Basic HTML formatting"""
    try:
        # Simple indentation for readability
        lines = code.split('\n')
        formatted_lines = []
        indent_level = 0
        
        for line in lines:
            stripped = line.strip()
            if not stripped:
                continue
                
            # Decrease indent for closing tags
            if stripped.startswith('</') and not stripped.startswith('</br>'):
                indent_level = max(0, indent_level - 1)
            
            # Add indented line
            formatted_lines.append('  ' * indent_level + stripped)
            
            # Increase indent for opening tags (but not self-closing)
            if (stripped.startswith('<') and not stripped.startswith('</') 
                and not stripped.endswith('/>') and not any(tag in stripped for tag in ['<br>', '<hr>', '<img', '<input', '<meta', '<link'])):
                indent_level += 1
        
        return '\n'.join(formatted_lines)
    except:
        return code

def save_html_to_file(code, topic):
    """Save HTML to a single file in the project directory"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"{topic.replace(' ', '_').lower()}_{timestamp}.html"
    path = os.path.join("projects", "bootstrap_agent", filename)
    
    with open(path, "w", encoding="utf-8") as f:
        f.write(prettify_html(code))
    
    print(f"✅ HTML saved to: {path}")
    return path

def display_html_preview(html_code):
    """Display a preview of the generated HTML"""
    print("\n" + "="*60)
    print("🎨 GENERATED HTML PREVIEW")
    print("="*60)
    
    # Extract title if present
    title_match = re.search(r'<title>(.*?)</title>', html_code, re.IGNORECASE)
    if title_match:
        print(f"📄 Title: {title_match.group(1)}")
    
    # Count elements
    img_count = len(re.findall(r'<img', html_code, re.IGNORECASE))
    section_count = len(re.findall(r'<section', html_code, re.IGNORECASE))
    
    print(f"🖼️  Images: {img_count}")
    print(f"📑 Sections: {section_count}")
    print(f"📏 Size: {len(html_code)} characters")
    print("="*60)

# === AGENT CREATION ===

def create_agent(name, system_message):
    return AssistantAgent(
        name=name,
        model_client=model_client,
        system_message=system_message
    )

async def generate_website():
    """Generate website using multiple specialized agents"""
    if not API_KEY:
        print("Error: AUTOGEN_API_KEY not found in environment variables")
        exit(1)
    
    print("\n🌐 Bootstrap Website Generator")
    print("=" * 40)
    topic = input("📝 Enter the topic for your webpage: ").strip() or "My Website"
    print(f"🎯 Generating website for: {topic}")

    # Initialize specialized agents
    bootstrap_agent = create_agent("bootstrap_agent",
        "Generate clean, responsive HTML using Bootstrap 5 CDN. Include: navbar, hero section, 2-3 content sections with placeholder for images, and footer. "
        "Use proper Bootstrap container, row, col classes. Add placeholder comments like <!-- IMAGE PLACEHOLDER --> where images should go. "
        "Return ONLY complete HTML code with Bootstrap CDN links, no explanations.")

    image_agent = create_agent("image_agent",
        "Add 3-4 relevant high-quality images using Unsplash URLs in this format: https://source.unsplash.com/800x600/?keyword "
        "Replace 'keyword' with words related to the topic. Use img tags with Bootstrap classes like 'img-fluid rounded' and descriptive alt text. "
        "Place images in appropriate sections. Example: <img src='https://source.unsplash.com/800x600/?technology' class='img-fluid rounded shadow' alt='Technology concept'> "
        "Return ONLY the complete updated HTML code with images added.")

    styling_agent = create_agent("styling_agent",
        "Enhance the website with beautiful custom CSS styling, gradients, shadows, and animations. "
        "Add inline CSS within <style> tags. Use modern design principles. Return ONLY HTML with embedded CSS.")

    content_agent = create_agent("content_agent",
        "Add comprehensive, engaging content about the topic. Include 4-5 informative paragraphs, "
        "bullet points, and relevant information. Make it professional and well-structured. Return ONLY the updated HTML.")

    ui_agent = create_agent("ui_agent",
        "Add interactive UI elements like buttons, cards, modals, and a simple contact form. "
        "Use Bootstrap components and add basic JavaScript for interactivity. Return ONLY HTML with embedded JS.")

    print("\n🔄 Generating website components...")

    # Step 1: Generate base HTML layout
    print("1. 🏗️  Creating Bootstrap structure...")
    msg1 = f"Create a complete Bootstrap 5 HTML website for: {topic}. Include CDN links and responsive layout."
    result1 = await safe_run_agent(bootstrap_agent, msg1)
    html1 = extract_html_content(result1) if result1 else ""
    print(f"   ✅ Generated {len(html1)} characters")

    # Step 2: Add online images
    print("2. 🖼️  Adding online images...")
    if html1:
        msg2 = f"Add relevant Unsplash images to this HTML for topic '{topic}': {html1}"
        result2 = await safe_run_agent(image_agent, msg2)
        html2 = extract_html_content(result2) if result2 else html1
        print(f"   ✅ Updated to {len(html2)} characters")
    else:
        html2 = ""
        print("   ❌ No base HTML to work with")

    # Step 3: Add custom styling
    print("3. 🎨 Adding custom styling...")
    if html2:
        msg3 = f"Add beautiful custom CSS styling to this HTML: {html2}"
        result3 = await safe_run_agent(styling_agent, msg3)
        html3 = extract_html_content(result3) if result3 else html2
    else:
        html3 = ""

    # Step 4: Add comprehensive content
    print("4. 📝 Adding content...")
    if html3:
        msg4 = f"Add detailed, engaging content about '{topic}' to this HTML: {html3}"
        result4 = await safe_run_agent(content_agent, msg4)
        html4 = extract_html_content(result4) if result4 else html3
    else:
        html4 = ""

    # Step 5: Add UI components
    print("5. ⚡ Adding interactive elements...")
    if html4:
        msg5 = f"Add interactive Bootstrap components and basic JavaScript to this HTML: {html4}"
        result5 = await safe_run_agent(ui_agent, msg5)
        html5 = extract_html_content(result5) if result5 else html4
    else:
        html5 = ""

    # Final HTML
    final_html = html5 or html4 or html3 or html2 or html1

    if final_html:
        print(f"\n📊 Final HTML size: {len(final_html)} characters")
        # Display preview and save
        display_html_preview(final_html)
        file_path = save_html_to_file(final_html, topic)
        
        print(f"\n🎉 Website generated successfully!")
        print(f"📁 File: {file_path}")
        print(f"💡 Tip: Open the HTML file in your browser to view the website!")
        
        # Ask if user wants to see the HTML code
        show_code = input("\n❓ Would you like to see the generated HTML code? (y/n): ").strip().lower()
        if show_code in ['y', 'yes']:
            print("\n" + "="*60)
            print("📄 GENERATED HTML CODE")
            print("="*60)
            print(prettify_html(final_html))
            print("="*60)
    else:
        print("❌ Failed to generate website. Please check your API key and try again.")
        print("🔍 Debug info:")
        print(f"   html1 length: {len(html1) if html1 else 0}")
        print(f"   html2 length: {len(html2) if html2 else 0}")
        print(f"   html3 length: {len(html3) if html3 else 0}")
        print(f"   html4 length: {len(html4) if html4 else 0}")
        print(f"   html5 length: {len(html5) if html5 else 0}")

# === MAIN ===
if __name__ == "__main__":
    import asyncio
    asyncio.run(generate_website())