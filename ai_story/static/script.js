// Handle custom category input visibility
document.getElementById('category').addEventListener('change', function() {
    const customInput = document.getElementById('customCategory');
    if (this.value === 'Custom') {
        customInput.style.display = 'block';
        customInput.required = true;
    } else {
        customInput.style.display = 'none';
        customInput.required = false;
    }
});

// Handle form submission
document.getElementById('storyForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const generateBtn = document.getElementById('generateBtn');
    const btnText = generateBtn.querySelector('.btn-text');
    const btnLoader = generateBtn.querySelector('.btn-loader');
    const outputSection = document.getElementById('outputSection');
    const errorMessage = document.getElementById('errorMessage');
    
    // Hide previous output and errors
    outputSection.style.display = 'none';
    errorMessage.style.display = 'none';
    
    // Disable button and show loading
    generateBtn.disabled = true;
    btnText.style.display = 'none';
    btnLoader.style.display = 'inline';
    
    // Collect form data
    const category = document.getElementById('category').value;
    const customCategory = document.getElementById('customCategory').value;
    const finalCategory = category === 'Custom' ? customCategory : category;
    
    const keywords = {
        characters: document.getElementById('characters').value.trim(),
        setting: document.getElementById('setting').value.trim(),
        themes: document.getElementById('themes').value.trim(),
        powers: document.getElementById('powers').value.trim(),
        tone: document.getElementById('tone').value,
        plot_points: document.getElementById('plot_points').value.trim()
    };
    
    // Remove empty fields
    Object.keys(keywords).forEach(key => {
        if (!keywords[key]) {
            delete keywords[key];
        }
    });
    
    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                category: finalCategory,
                keywords: keywords
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to generate story');
        }
        
        if (data.success) {
            // Display the story
            document.getElementById('storyTitle').textContent = data.title;
            
            // Format story content (preserve paragraphs)
            const storyContent = document.getElementById('storyContent');
            const storyText = data.story;
            
            // Split by double newlines or single newlines if they look like paragraph breaks
            const paragraphs = storyText.split(/\n\s*\n/).filter(p => p.trim());
            
            if (paragraphs.length > 0) {
                storyContent.innerHTML = paragraphs.map(p => 
                    `<p>${p.trim().replace(/\n/g, ' ')}</p>`
                ).join('');
            } else {
                // Fallback: split by single newlines
                const lines = storyText.split('\n').filter(l => l.trim());
                storyContent.innerHTML = lines.map(line => 
                    `<p>${line.trim()}</p>`
                ).join('');
            }
            
            // Display ending if available
            const endingDiv = document.getElementById('storyEnding');
            if (data.ending) {
                endingDiv.textContent = data.ending;
                endingDiv.style.display = 'block';
            } else {
                endingDiv.style.display = 'none';
            }
            
            outputSection.style.display = 'block';
            
            // Scroll to output
            outputSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        } else {
            throw new Error(data.error || 'Unknown error occurred');
        }
        
    } catch (error) {
        errorMessage.textContent = `Error: ${error.message}`;
        errorMessage.style.display = 'block';
        console.error('Error generating story:', error);
    } finally {
        // Re-enable button
        generateBtn.disabled = false;
        btnText.style.display = 'inline';
        btnLoader.style.display = 'none';
    }
});

// Reset form function
function resetForm() {
    document.getElementById('storyForm').reset();
    document.getElementById('outputSection').style.display = 'none';
    document.getElementById('errorMessage').style.display = 'none';
    document.getElementById('customCategory').style.display = 'none';
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}



