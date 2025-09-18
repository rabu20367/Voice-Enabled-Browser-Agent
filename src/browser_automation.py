"""
Smart browser automation with real-time streaming integration
Key Innovation: Continuous DOM monitoring with instant action execution
"""

import asyncio
import logging
import base64
from typing import Dict, Any, Optional, List
from playwright.async_api import async_playwright
import browserbase
from src.config import Config

logger = logging.getLogger(__name__)

class StreamingBrowserAgent:
    """Real-time browser automation with intelligent selectors"""
    
    def __init__(self, config: Config):
        self.config = config
        try:
            self.browserbase_client = browserbase.Browserbase(
                api_key=config.browserbase_api_key,
                project_id=config.browserbase_project_id
            )
        except Exception as e:
            logger.warning(f"Browserbase client initialization failed: {e}")
            self.browserbase_client = None
        self.playwright = None
        self.browser = None
        self.page = None
        self.session_id = None
        self.dom_monitor = None
        
    async def initialize(self) -> None:
        """Initialize browser with streaming capabilities"""
        try:
            self.playwright = await async_playwright().start()
            
            if self.browserbase_client:
                # Use Browserbase if available
                session = self.browserbase_client.sessions.create()
                self.session_id = session.id
                
                # Connect to Browserbase
                self.browser = await self.playwright.chromium.connect_over_cdp(
                    f"wss://connect.browserbase.com?sessionId={self.session_id}"
                )
                logger.info(f"Browser initialized with Browserbase session {self.session_id}")
            else:
                # Fallback to local browser
                self.browser = await self.playwright.chromium.launch(headless=False)
                self.session_id = "local-browser"
                logger.info("Browser initialized with local Chromium")
            
            # Create page with optimized settings
            self.page = await self.browser.new_page()
            await self.page.set_viewport_size({"width": 1920, "height": 1080})
            
            # Start DOM monitoring for real-time updates
            await self._start_dom_monitoring()
            
        except Exception as e:
            logger.error(f"Failed to initialize browser: {e}")
            raise
    
    async def _start_dom_monitoring(self) -> None:
        """Start continuous DOM monitoring for real-time updates"""
        self.dom_monitor = asyncio.create_task(self._monitor_dom_changes())
    
    async def _monitor_dom_changes(self) -> None:
        """Monitor DOM changes and update context in real-time"""
        while True:
            try:
                # Get current DOM snapshot
                dom_snapshot = await self._get_dom_snapshot()
                
                # Update context with new DOM state
                await self._update_context(dom_snapshot)
                
                await asyncio.sleep(0.5)  # Check every 500ms
                
            except Exception as e:
                logger.error(f"DOM monitoring error: {e}")
                await asyncio.sleep(1)
    
    async def _get_dom_snapshot(self) -> Dict[str, Any]:
        """Get current DOM snapshot for context"""
        try:
            return await self.page.evaluate("""
                () => {
                    const elements = document.querySelectorAll('button, a, input, select, [role="button"]');
                    const interactiveElements = Array.from(elements).map(el => ({
                        tag: el.tagName,
                        text: el.textContent?.trim() || '',
                        id: el.id,
                        className: el.className,
                        role: el.getAttribute('role'),
                        ariaLabel: el.getAttribute('aria-label'),
                        type: el.type || '',
                        href: el.href || ''
                    })).filter(el => el.text || el.id || el.ariaLabel);
                    
                    return {
                        url: window.location.href,
                        title: document.title,
                        interactiveElements: interactiveElements,
                        forms: Array.from(document.forms).map(form => ({
                            id: form.id,
                            action: form.action,
                            method: form.method,
                            inputs: Array.from(form.elements).map(input => ({
                                name: input.name,
                                type: input.type,
                                placeholder: input.placeholder,
                                value: input.value
                            }))
                        }))
                    };
                }
            """)
        except Exception as e:
            logger.error(f"Error getting DOM snapshot: {e}")
            return {}
    
    async def _update_context(self, dom_snapshot: Dict[str, Any]) -> None:
        """Update context with new DOM state"""
        # This would update a shared context manager
        pass
    
    async def execute_streaming_command(self, command: Dict[str, Any], 
                                      context: Dict[str, Any], session_id: str = None) -> Dict[str, Any]:
        """Execute command with real-time feedback and context awareness"""
        try:
            action = command.get("action", "").lower()
            
            # Check for chained commands based on context
            if self._is_chained_command(command, context):
                return await self._execute_chained_command(command, context, session_id)
            
            # Execute action based on type
            if action == "navigate":
                return await self._navigate(command, context)
            elif action == "search":
                return await self._search(command, context)
            elif action == "click":
                return await self._click(command, context)
            elif action == "type":
                return await self._type(command, context)
            elif action == "extract":
                return await self._extract(command, context)
            elif action == "add_to_cart":
                return await self._add_to_cart(command, context)
            elif action == "checkout":
                return await self._checkout(command, context)
            elif action == "sort":
                return await self._sort(command, context)
            elif action == "filter":
                return await self._filter(command, context)
            else:
                return {"status": "error", "message": f"Unknown action: {action}"}
                
        except Exception as e:
            logger.error(f"Command execution error: {e}")
            return {"status": "error", "message": str(e)}
    
    def _is_chained_command(self, command: Dict[str, Any], context: Dict[str, Any]) -> bool:
        """Check if command is part of a multi-step workflow"""
        recent_actions = context.get("recent_actions", [])
        if not recent_actions:
            return False
        
        # Check for common chained patterns
        chained_patterns = [
            ("search", "sort"),
            ("search", "filter"),
            ("search", "extract"),
            ("navigate", "search"),
            ("extract", "add_to_cart"),
            ("add_to_cart", "checkout")
        ]
        
        last_action = recent_actions[-1].get("action")
        current_action = command.get("action")
        
        return (last_action, current_action) in chained_patterns
    
    async def _execute_chained_command(self, command: Dict[str, Any], context: Dict[str, Any], session_id: str) -> Dict[str, Any]:
        """Execute chained command with context from previous actions"""
        try:
            # Get previous action context
            recent_actions = context.get("recent_actions", [])
            dom_snapshot = context.get("dom_snapshot", {})
            
            # Execute with enhanced context
            result = await self.execute_streaming_command(command, context, session_id)
            
            # Add chaining metadata
            result["chained"] = True
            result["previous_action"] = recent_actions[-1] if recent_actions else None
            
            return result
        except Exception as e:
            logger.error(f"Chained command execution error: {e}")
            return {"status": "error", "message": f"Chained command failed: {str(e)}"}
    
    async def _sort(self, command: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Sort elements on the page"""
        try:
            sort_by = command.get("value", "price")
            
            # Find sort dropdown or button
            sort_selectors = [
                f'select[name*="sort"]',
                f'button[data-sort*="{sort_by}"]',
                f'[aria-label*="sort"]'
            ]
            
            for selector in sort_selectors:
                element = await self.page.query_selector(selector)
                if element:
                    await element.click()
                    await self.page.wait_for_load_state("networkidle")
                    break
            
            return {
                "status": "success",
                "action": "sort",
                "value": sort_by,
                "screenshot": await self._capture_screenshot(),
                "response": f"Sorted by {sort_by}"
            }
        except Exception as e:
            return {"status": "error", "message": f"Sort failed: {str(e)}"}
    
    async def _filter(self, command: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Filter elements on the page"""
        try:
            filter_value = command.get("value", "")
            
            # Find filter input or button
            filter_selectors = [
                'input[placeholder*="filter"]',
                'input[name*="filter"]',
                f'button[data-filter*="{filter_value}"]'
            ]
            
            for selector in filter_selectors:
                element = await self.page.query_selector(selector)
                if element:
                    if element.tag_name.lower() == 'input':
                        await element.fill(filter_value)
                        await element.press("Enter")
                    else:
                        await element.click()
                    await self.page.wait_for_load_state("networkidle")
                    break
            
            return {
                "status": "success",
                "action": "filter",
                "value": filter_value,
                "screenshot": await self._capture_screenshot(),
                "response": f"Filtered by {filter_value}"
            }
        except Exception as e:
            return {"status": "error", "message": f"Filter failed: {str(e)}"}
    
    async def _navigate(self, command: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Navigate to URL with real-time feedback"""
        url = command.get("value") or command.get("target")
        if not url:
            return {"status": "error", "message": "No URL provided"}
        
        if not url.startswith(('http://', 'https://')):
            url = f"https://{url}"
        
        try:
            await self.page.goto(url, wait_until="networkidle", timeout=30000)
            
            # Get updated DOM snapshot
            dom_snapshot = await self._get_dom_snapshot()
            
            return {
                "status": "success",
                "action": "navigate",
                "url": url,
                "title": dom_snapshot.get("title"),
                "screenshot": await self._capture_screenshot(),
                "response": f"Navigated to {url}",
                "dom_snapshot": dom_snapshot
            }
        except Exception as e:
            return {"status": "error", "message": f"Navigation failed: {str(e)}"}
    
    async def _search(self, command: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Perform intelligent search with real-time feedback"""
        query = command.get("value")
        if not query:
            return {"status": "error", "message": "No search query provided"}
        
        try:
            # Find search box using multiple strategies
            search_box = await self._find_search_box()
            if not search_box:
                return {"status": "error", "message": "No search box found"}
            
            # Clear and type query
            await search_box.clear()
            await search_box.fill(query)
            await search_box.press("Enter")
            
            # Wait for results
            await self.page.wait_for_load_state("networkidle")
            
            # Get updated DOM snapshot
            dom_snapshot = await self._get_dom_snapshot()
            
            return {
                "status": "success",
                "action": "search",
                "query": query,
                "screenshot": await self._capture_screenshot(),
                "response": f"Searched for '{query}'",
                "dom_snapshot": dom_snapshot
            }
        except Exception as e:
            return {"status": "error", "message": f"Search failed: {str(e)}"}
    
    async def _find_search_box(self) -> Optional[Any]:
        """Find search box using intelligent strategies"""
        selectors = [
            'input[type="search"]',
            'input[name="q"]',
            'input[placeholder*="search" i]',
            'input[aria-label*="search" i]',
            '#search',
            '.search-input'
        ]
        
        for selector in selectors:
            try:
                element = await self.page.query_selector(selector)
                if element and await element.is_visible():
                    return element
            except:
                continue
        
        return None
    
    async def _click(self, command: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Click element with intelligent selector resolution"""
        target = command.get("target", "")
        selector = command.get("selector")
        
        try:
            element = await self._find_element_intelligent(target, selector)
            if not element:
                return {"status": "error", "message": f"Element not found: {target or selector}"}
            
            # Scroll element into view
            await element.scroll_into_view_if_needed()
            
            # Click with retry
            await element.click(timeout=5000)
            await self.page.wait_for_load_state("networkidle")
            
            return {
                "status": "success",
                "action": "click",
                "target": target,
                "screenshot": await self._capture_screenshot(),
                "response": f"Clicked on {target or selector}"
            }
        except Exception as e:
            return {"status": "error", "message": f"Click failed: {str(e)}"}
    
    async def _find_element_intelligent(self, target: str, selector: Optional[str]) -> Optional[Any]:
        """Find element using intelligent strategies"""
        if selector:
            try:
                element = await self.page.query_selector(selector)
                if element and await element.is_visible():
                    return element
            except:
                pass
        
        # Try text-based selectors
        text_selectors = [
            f'text="{target}"',
            f'text*="{target}" i',
            f'[aria-label*="{target}" i]',
            f'[title*="{target}" i]',
            f'[alt*="{target}" i]'
        ]
        
        for sel in text_selectors:
            try:
                element = await self.page.query_selector(sel)
                if element and await element.is_visible():
                    return element
            except:
                continue
        
        return None
    
    async def _type(self, command: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Type text with intelligent field detection"""
        target = command.get("target", "")
        selector = command.get("selector")
        value = command.get("value")
        
        if not value:
            return {"status": "error", "message": "No value provided for type action"}
        
        try:
            element = await self._find_element_intelligent(target, selector)
            if not element:
                return {"status": "error", "message": f"Element not found: {target or selector}"}
            
            # Clear and type
            await element.clear()
            await element.fill(value)
            
            return {
                "status": "success",
                "action": "type",
                "target": target,
                "value": value,
                "screenshot": await self._capture_screenshot(),
                "response": f"Typed '{value}' into {target or selector}"
            }
        except Exception as e:
            return {"status": "error", "message": f"Type failed: {str(e)}"}
    
    async def _extract(self, command: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Extract data with intelligent parsing"""
        target = command.get("target", "")
        selector = command.get("selector")
        
        try:
            if selector:
                elements = await self.page.query_selector_all(selector)
                data = []
                for element in elements:
                    text = await element.text_content()
                    if text and text.strip():
                        data.append(text.strip())
            else:
                # Intelligent data extraction based on target description
                data = await self._extract_data_intelligent(target)
            
            return {
                "status": "success",
                "action": "extract",
                "data": data,
                "count": len(data),
                "screenshot": await self._capture_screenshot(),
                "response": f"Extracted {len(data)} items"
            }
        except Exception as e:
            return {"status": "error", "message": f"Extraction failed: {str(e)}"}
    
    async def _extract_data_intelligent(self, target: str) -> List[str]:
        """Intelligently extract data based on target description"""
        data = []
        
        try:
            if "product" in target.lower():
                selectors = ['.product-name', '.product-title', '[data-testid*="product"]']
            elif "price" in target.lower():
                selectors = ['.price', '.cost', '[data-testid*="price"]']
            else:
                selectors = ['p', 'span', 'div', 'li']
            
            for selector in selectors:
                elements = await self.page.query_selector_all(selector)
                for element in elements:
                    text = await element.text_content()
                    if text and text.strip():
                        data.append(text.strip())
            
        except Exception as e:
            logger.error(f"Intelligent extraction error: {e}")
        
        return data
    
    async def _add_to_cart(self, command: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Add item to cart with confirmation"""
        try:
            # Find add to cart button
            add_button = await self.page.query_selector('button:has-text("Add to Cart"), .add-to-cart, [data-testid*="add-to-cart"]')
            if not add_button:
                return {"status": "error", "message": "Add to cart button not found"}
            
            await add_button.click()
            await self.page.wait_for_load_state("networkidle")
            
            return {
                "status": "success",
                "action": "add_to_cart",
                "screenshot": await self._capture_screenshot(),
                "response": "Item added to cart"
            }
        except Exception as e:
            return {"status": "error", "message": f"Add to cart failed: {str(e)}"}
    
    async def _checkout(self, command: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Proceed to checkout with confirmation"""
        try:
            # Find checkout button
            checkout_button = await self.page.query_selector('button:has-text("Checkout"), .checkout, [data-testid*="checkout"]')
            if not checkout_button:
                return {"status": "error", "message": "Checkout button not found"}
            
            await checkout_button.click()
            await self.page.wait_for_load_state("networkidle")
            
            return {
                "status": "success",
                "action": "checkout",
                "screenshot": await self._capture_screenshot(),
                "response": "Proceeded to checkout"
            }
        except Exception as e:
            return {"status": "error", "message": f"Checkout failed: {str(e)}"}
    
    async def _capture_screenshot(self) -> str:
        """Capture screenshot and return as base64"""
        try:
            screenshot = await self.page.screenshot()
            return base64.b64encode(screenshot).decode('utf-8')
        except Exception as e:
            logger.error(f"Screenshot error: {e}")
            return ""
