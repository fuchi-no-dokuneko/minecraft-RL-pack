import assert from 'node:assert/strict';
export async function inventory(page,h){
 await page.locator('#actor-controls details').nth(1).locator('summary').click();
 let a=await h.action('craft');assert.equal(a.inventory[0].id,'minecraft_rl:gun');
 await page.locator('#target-slot').selectOption('5');a=await h.action('inventory_move');assert.equal(a.inventory[5].id,'minecraft_rl:gun');
 await page.locator('#slot').selectOption('5');await page.locator('#target-slot').selectOption('0');await h.action('inventory_move');
 await page.locator('#slot').selectOption('0');a=await h.action('equip');assert.equal(a.equipment.mainhand.id,'minecraft_rl:gun');
 await page.locator('#slot').selectOption('6');a=await h.action('equip');assert.equal(a.equipment.chest.id,'minecraft_rl:vest');
 await page.locator('#equipment').selectOption('chest');a=await h.action('unequip');assert.equal(a.inventory[6].id,'minecraft_rl:vest');
 await page.locator('#slot').selectOption('0');await page.locator('#equipment').selectOption('mainhand');await h.action('unequip');
 await h.action('drop');a=await h.action('pickup');assert.equal(a.inventory[0].id,'minecraft_rl:gun');await h.action('equip');
 const blocks=a.inventory[4].count;a=await h.action('place');assert.equal(a.inventory[4].count,blocks-1);await h.action('dig');
}
