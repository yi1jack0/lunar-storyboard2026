/**
 * Unit Tests for History and References Grid Components
 * 
 * Run in browser console after page load, or with a test runner like Jest (with jsdom).
 * 
 * Usage in browser console:
 *   1. Open the app in browser
 *   2. Open DevTools (F12) -> Console
 *   3. Copy-paste this file's content
 *   4. Call: runSidebarTests()
 */

// ===== TEST UTILITIES =====
const TestUtils = {
    results: [],
    
    assert(condition, testName) {
        this.results.push({
            name: testName,
            passed: condition,
            error: condition ? null : 'Assertion failed'
        });
        return condition;
    },
    
    assertEqual(actual, expected, testName) {
        const passed = actual === expected;
        this.results.push({
            name: testName,
            passed,
            error: passed ? null : `Expected ${expected}, got ${actual}`
        });
        return passed;
    },
    
    assertExists(element, testName) {
        const passed = element !== null && element !== undefined;
        this.results.push({
            name: testName,
            passed,
            error: passed ? null : 'Element not found'
        });
        return passed;
    },
    
    reset() {
        this.results = [];
    },
    
    printResults() {
        console.log('\n===== TEST RESULTS =====');
        let passed = 0, failed = 0;
        
        this.results.forEach(r => {
            if (r.passed) {
                console.log(`✅ ${r.name}`);
                passed++;
            } else {
                console.log(`❌ ${r.name}: ${r.error}`);
                failed++;
            }
        });
        
        console.log(`\n📊 Total: ${passed} passed, ${failed} failed`);
        return { passed, failed };
    }
};

// ===== HISTORY TESTS =====
function testHistoryGrid() {
    console.log('\n--- Testing History Grid ---');
    
    // Test 1: Grid element exists
    const grid = document.getElementById('historyGrid');
    TestUtils.assertExists(grid, 'History grid element exists');
    
    // Test 2: Has correct class
    TestUtils.assert(
        grid && grid.classList.contains('history-grid'),
        'History grid has history-grid class'
    );
    
    // Test 3: Has section-content class for collapse functionality
    TestUtils.assert(
        grid && grid.classList.contains('section-content'),
        'History grid has section-content class'
    );
    
    // Test 4: Test addToHistory function exists
    TestUtils.assert(
        typeof addToHistory === 'function',
        'addToHistory function exists'
    );
    
    // Test 5: Test adding to history
    if (typeof addToHistory === 'function') {
        const testImage = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='; // 1x1 red pixel
        const initialLength = historyImages.length;
        addToHistory(testImage);
        
        TestUtils.assert(
            historyImages.length === initialLength + 1,
            'addToHistory increases historyImages array'
        );
        
        TestUtils.assert(
            historyImages[0] === testImage,
            'New image is added at the beginning (unshift)'
        );
        
        // Check DOM updated
        const thumbs = grid.querySelectorAll('.history-thumb');
        TestUtils.assert(
            thumbs.length > 0,
            'History thumbs are rendered in DOM'
        );
    }
    
    // Test 6: History limit (max 6)
    if (typeof addToHistory === 'function') {
        const testImage = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==';
        for (let i = 0; i < 10; i++) {
            addToHistory(testImage);
        }
        TestUtils.assert(
            historyImages.length <= 6,
            'History is limited to 6 items max'
        );
    }
}

// ===== REFERENCES TESTS =====
function testReferencesGrid() {
    console.log('\n--- Testing References Grid ---');
    
    // Test 1: Grid element exists
    const grid = document.getElementById('referencesGrid');
    TestUtils.assertExists(grid, 'References grid element exists');
    
    // Test 2: Has correct class
    TestUtils.assert(
        grid && grid.classList.contains('references-grid'),
        'References grid has references-grid class'
    );
    
    // Test 3: Has section-content class
    TestUtils.assert(
        grid && grid.classList.contains('section-content'),
        'References grid has section-content class'
    );
    
    // Test 4: Grid CSS is applied (2 columns)
    if (grid) {
        const style = window.getComputedStyle(grid);
        TestUtils.assert(
            style.display === 'grid',
            'References grid has display: grid'
        );
    }
    
    // Test 5: appendReferenceImage function exists
    TestUtils.assert(
        typeof appendReferenceImage === 'function',
        'appendReferenceImage function exists'
    );
    
    // Test 6: Test adding reference image
    if (typeof appendReferenceImage === 'function' && grid) {
        const testImage = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==';
        
        // Clear existing content
        grid.innerHTML = '<div class="empty-state">Test</div><div class="reference-decoration"></div>';
        
        appendReferenceImage('test_view', testImage);
        
        // Empty state should be removed
        TestUtils.assert(
            grid.querySelector('.empty-state') === null,
            'appendReferenceImage removes empty-state'
        );
        
        // Decoration should be removed
        TestUtils.assert(
            grid.querySelector('.reference-decoration') === null,
            'appendReferenceImage removes reference-decoration'
        );
        
        // Thumb should be added
        const thumb = grid.querySelector('.reference-thumb');
        TestUtils.assertExists(thumb, 'Reference thumb is created');
        
        // Image should have correct src
        if (thumb) {
            const img = thumb.querySelector('img');
            TestUtils.assert(
                img && img.src.includes('base64'),
                'Reference thumb contains base64 image'
            );
        }
    }
    
    // Test 7: displayReferenceImages function exists
    TestUtils.assert(
        typeof displayReferenceImages === 'function',
        'displayReferenceImages function exists'
    );
    
    // Test 8: Test display multiple reference images
    if (typeof displayReferenceImages === 'function' && grid) {
        const testImages = {
            'front': 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==',
            'side': 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='
        };
        
        displayReferenceImages(testImages);
        
        const thumbs = grid.querySelectorAll('.reference-thumb');
        TestUtils.assertEqual(
            thumbs.length,
            2,
            'displayReferenceImages creates correct number of thumbs'
        );
    }
}

// ===== CSS TESTS =====
function testSidebarCSS() {
    console.log('\n--- Testing Sidebar CSS ---');
    
    // Test history-thumb aspect ratio
    const historyGrid = document.getElementById('historyGrid');
    if (historyGrid) {
        const testThumb = document.createElement('div');
        testThumb.className = 'history-thumb';
        historyGrid.appendChild(testThumb);
        
        const style = window.getComputedStyle(testThumb);
        TestUtils.assert(
            style.aspectRatio === '16 / 9' || style.aspectRatio === '16/9',
            'history-thumb has aspect-ratio: 16/9'
        );
        
        testThumb.remove();
    }
    
    // Test reference-thumb aspect ratio
    const referencesGrid = document.getElementById('referencesGrid');
    if (referencesGrid) {
        const testThumb = document.createElement('div');
        testThumb.className = 'reference-thumb';
        referencesGrid.appendChild(testThumb);
        
        const style = window.getComputedStyle(testThumb);
        TestUtils.assert(
            style.aspectRatio === '1 / 1' || style.aspectRatio === '1/1',
            'reference-thumb has aspect-ratio: 1/1'
        );
        
        testThumb.remove();
    }
}

// ===== TOGGLE TESTS =====
function testToggleSection() {
    console.log('\n--- Testing Toggle Functionality ---');
    
    // Test toggleSection function exists
    TestUtils.assert(
        typeof toggleSection === 'function',
        'toggleSection function exists'
    );
    
    // Test history toggle
    const historyGrid = document.getElementById('historyGrid');
    const historyBtn = document.querySelector('[onclick*="historyGrid"]');
    
    if (historyGrid && historyBtn) {
        const wasCollapsed = historyGrid.classList.contains('collapsed');
        toggleSection('historyGrid', historyBtn);
        
        TestUtils.assert(
            historyGrid.classList.contains('collapsed') !== wasCollapsed,
            'toggleSection toggles collapsed class on history'
        );
        
        // Toggle back
        toggleSection('historyGrid', historyBtn);
    }
    
    // Test references toggle
    const referencesGrid = document.getElementById('referencesGrid');
    const referencesBtn = document.querySelector('[onclick*="referencesGrid"]');
    
    if (referencesGrid && referencesBtn) {
        const wasCollapsed = referencesGrid.classList.contains('collapsed');
        toggleSection('referencesGrid', referencesBtn);
        
        TestUtils.assert(
            referencesGrid.classList.contains('collapsed') !== wasCollapsed,
            'toggleSection toggles collapsed class on references'
        );
        
        // Toggle back
        toggleSection('referencesGrid', referencesBtn);
    }
}

// ===== STORY PANEL TESTS =====
function testStoryPanel() {
    console.log('\n--- Testing Story Panel ---');
    
    // Test 1: Story panel element exists
    const panel = document.getElementById('storyPanel');
    TestUtils.assertExists(panel, 'Story panel element exists');
    
    // Test 2: Story panel has correct class
    TestUtils.assert(
        panel && panel.classList.contains('story-panel'),
        'Story panel has story-panel class'
    );
    
    // Test 3: Story panel starts collapsed
    TestUtils.assert(
        panel && panel.classList.contains('collapsed'),
        'Story panel starts collapsed'
    );
    
    // Test 4: Toggle button exists
    const toggleBtn = document.getElementById('storyToggleBtn');
    TestUtils.assertExists(toggleBtn, 'Story toggle button exists');
    
    // Test 5: Toggle button has correct class
    TestUtils.assert(
        toggleBtn && toggleBtn.classList.contains('story-toggle-btn'),
        'Toggle button has story-toggle-btn class'
    );
    
    // Test 6: Story text element exists
    const storyText = document.getElementById('storyText');
    TestUtils.assertExists(storyText, 'Story text element exists');
    
    // Test 7: Story text has correct class
    TestUtils.assert(
        storyText && storyText.classList.contains('story-text'),
        'Story text has story-text class'
    );
    
    // Test 8: Controlled prompt section exists
    const controlledSection = document.getElementById('controlledPromptSection');
    TestUtils.assertExists(controlledSection, 'Controlled prompt section exists');
    
    // Test 9: Story prompt section exists
    const storySection = document.getElementById('storyPromptSection');
    TestUtils.assertExists(storySection, 'Story prompt section exists');
    
    // Test 10: toggleStoryPanel function exists
    TestUtils.assert(
        typeof toggleStoryPanel === 'function',
        'toggleStoryPanel function exists'
    );
    
    // Test 11: Test toggle functionality
    if (typeof toggleStoryPanel === 'function' && panel && toggleBtn) {
        // Make button visible first
        toggleBtn.style.display = 'flex';
        
        const wasCollapsed = panel.classList.contains('collapsed');
        toggleStoryPanel();
        
        TestUtils.assert(
            panel.classList.contains('collapsed') !== wasCollapsed,
            'toggleStoryPanel toggles collapsed class'
        );
        
        // Check button text changed
        TestUtils.assert(
            toggleBtn.innerHTML.includes('Hide') || toggleBtn.innerHTML.includes('view'),
            'Toggle button text updates on toggle'
        );
        
        // Toggle back
        toggleStoryPanel();
    }
    
    // Test 12: copyStoryText function exists
    TestUtils.assert(
        typeof copyStoryText === 'function',
        'copyStoryText function exists'
    );
}

// ===== STORY PANEL CSS TESTS =====
function testStoryPanelCSS() {
    console.log('\n--- Testing Story Panel CSS ---');
    
    const panel = document.getElementById('storyPanel');
    const toggleBtn = document.getElementById('storyToggleBtn');
    
    // Test panel CSS
    if (panel) {
        // Temporarily remove collapsed to test expanded styles
        const wasCollapsed = panel.classList.contains('collapsed');
        panel.classList.remove('collapsed');
        
        const panelStyle = window.getComputedStyle(panel);
        
        TestUtils.assert(
            panelStyle.borderRadius !== '0px',
            'Story panel has border-radius'
        );
        
        TestUtils.assert(
            panelStyle.overflow === 'hidden',
            'Story panel has overflow: hidden'
        );
        
        // Restore collapsed state
        if (wasCollapsed) panel.classList.add('collapsed');
    }
    
    // Test toggle button CSS
    if (toggleBtn) {
        toggleBtn.style.display = 'flex';
        const btnStyle = window.getComputedStyle(toggleBtn);
        
        TestUtils.assert(
            btnStyle.cursor === 'pointer',
            'Toggle button has cursor: pointer'
        );
        
        TestUtils.assert(
            btnStyle.borderRadius !== '0px',
            'Toggle button has border-radius'
        );
    }
    
    // Test collapsed state hides panel
    if (panel) {
        panel.classList.add('collapsed');
        const collapsedStyle = window.getComputedStyle(panel);
        
        TestUtils.assert(
            collapsedStyle.maxHeight === '0px' || collapsedStyle.display === 'none' || collapsedStyle.opacity === '0',
            'Collapsed panel is hidden (maxHeight: 0, display: none, or opacity: 0)'
        );
    }
}

// ===== MAIN TEST RUNNER =====
function runSidebarTests() {
    console.log('🧪 Starting Sidebar Unit Tests...\n');
    TestUtils.reset();
    
    try {
        testHistoryGrid();
        testReferencesGrid();
        testSidebarCSS();
        testToggleSection();
        testStoryPanel();
        testStoryPanelCSS();
    } catch (error) {
        console.error('Test runner error:', error);
    }
    
    return TestUtils.printResults();
}

// Auto-run if in test environment
if (typeof window !== 'undefined' && window.location.search.includes('runTests=true')) {
    window.addEventListener('DOMContentLoaded', () => {
        setTimeout(runSidebarTests, 1000);
    });
}

// Export for module usage
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { runSidebarTests, TestUtils };
}
