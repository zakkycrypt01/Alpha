require('dotenv').config();
const { ethers } = require('ethers');

const RPC_URL = process.env.RPC_URL || 'wss://base.drpc.org';
const HTTP_RPC_URL = process.env.HTTP_RPC_URL || 'https://mainnet.base.org';

const TELEGRAM_BOT_TOKEN = process.env.TELEGRAM_BOT_TOKEN;
const TELEGRAM_CHAT_ID = process.env.TELEGRAM_CHAT_ID;

async function sendTelegramAlert(message) {
    if (!TELEGRAM_BOT_TOKEN || !TELEGRAM_CHAT_ID) return;
    try {
        const url = `https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage`;
        await fetch(url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                chat_id: TELEGRAM_CHAT_ID,
                text: message,
                parse_mode: 'Markdown'
            })
        });
    } catch (e) {
        console.error(`[!] Telegram Error: ${e.message}`);
    }
}

async function main() {
    console.log(`[*] Base Hunter (JS) Starting...`);
    if (TELEGRAM_BOT_TOKEN) console.log(`[*] Telegram Alerts Enabled -> ${TELEGRAM_CHAT_ID}`);
    
    let provider;
    try {
        // Try WebSocket first for real-time events
        console.log(`[*] Connecting to WebSocket: ${RPC_URL}`);
        provider = new ethers.WebSocketProvider(RPC_URL);
        
        // Test connection
        const network = await provider.getNetwork();
        console.log(`[+] Connected to Base Mainnet (Chain ID: ${network.chainId})`);
    } catch (e) {
        console.log(`[!] WebSocket failed: ${e.message}`);
        console.log(`[*] Falling back to HTTP: ${HTTP_RPC_URL}`);
        provider = new ethers.JsonRpcProvider(HTTP_RPC_URL);
    }

    console.log(`[*] Scanning for Whales (> 1 ETH) & New Contracts...`);

    provider.on("block", async (blockNumber) => {
        try {
            const block = await provider.getBlock(blockNumber, true); // true = include txs
            if (!block || !block.prefetchedTransactions) return;

            const txs = block.prefetchedTransactions;
            console.log(`[BLOCK ${blockNumber}] ${txs.length} txs | Time: ${new Date(block.timestamp * 1000).toISOString()}`);

            let whaleCount = 0;
            
            for (const tx of txs) {
                const value = parseFloat(ethers.formatEther(tx.value));
                
                // 1. New Liquidity / Token Deployment
                if (!tx.to && value >= 0.5) {
                    const msg = `🚨 *POTENTIAL GEM DETECTED*\n` +
                                `💰 Seeded: ${value.toFixed(2)} ETH\n` +
                                `👨‍💻 Deployer: \`${tx.from}\`\n` +
                                `🔗 [View on Basescan](https://basescan.org/tx/${tx.hash})`;
                    console.log(msg);
                    sendTelegramAlert(msg);
                }

                const ROUTERS = [
                    '0x3fC91A3afd70395Cd496C647d5a6CC9D4B2b7FAD', // Uniswap
                    '0xcF77a3Ba9A5CA399B7c97c74d54e5b1Beb874E43'  // Aerodrome
                ];

                if (ROUTERS.includes(tx.to) && value >= 0.5) {
                     const msg = `🐋 *WHALE BUY IN*\n` +
                                 `💰 Amount: ${value.toFixed(2)} ETH\n` +
                                 `👛 Wallet: \`${tx.from}\`\n` +
                                 `🔄 Router: ${tx.to === ROUTERS[0] ? 'Uniswap' : 'Aerodrome'}\n` +
                                 `🔗 [View on Basescan](https://basescan.org/tx/${tx.hash})`;
                     console.log(msg);
                     sendTelegramAlert(msg);
                }
            }
            
            if (whaleCount === 0) {
                 // console.log("  (No whales this block)");
            }

        } catch (err) {
            console.error(`[!] Error processing block ${blockNumber}:`, err.message);
        }
    });

    // Keep process alive
    process.on('SIGINT', () => {
        console.log('\n[*] Stopping Hunter...');
        process.exit();
    });
}

main().catch(console.error);
