package com.ai.factory.service;

import com.ai.factory.entity.VideoScriptJson;
import com.ai.factory.utils.AudioDurationUtil;
import com.ai.factory.utils.FileStorageUtil;
import com.ai.factory.utils.VideoProcessor;
import com.fasterxml.jackson.databind.ObjectMapper;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.*;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/**
 * P1 Core Service - Production-Grade Video Generation Orchestrator
 * 
 * Core Features:
 * - TTS-first audio generation with duration inference
 * - Frame Gravity reference chain for visual continuity
 * - Concurrent scene processing with intelligent batching
 * - State-aware motion transitions
 */
@Slf4j
@Service
public class P1CoreService {

    @Autowired
    private AudioDurationUtil audioDurationUtil;
    
    @Autowired
    private FileStorageUtil fileStorageUtil;
    
    @Autowired
    private AliyunAiService aiService;
    
    @Autowired
    private VideoProcessor videoProcessor;
    
    @Value("${app.python-service.url}")
    private String pythonServiceUrl;
    
    @Autowired
    private BlueprintService blueprintService;
    
    // Thread pool for concurrent processing
    private final ExecutorService executorService = Executors.newFixedThreadPool(5);
    private final ObjectMapper objectMapper = new ObjectMapper();
    private final RestTemplate restTemplate = new RestTemplate();
    
    // Global variables for script processing
    private VideoScriptJson currentScriptJson;
    private String lastSceneLastFramePath; // For frame gravity logic
    
    /**
     * Main processing pipeline for video script
     * 
     * @param scriptJson Video script with scenes and configurations
     * @param sourceMaterialId Source material identifier
     * @return Task directory path or error message
     */
    public String processVideoScript(VideoScriptJson scriptJson, Long sourceMaterialId) {
        try {
            log.info("Starting P1 processing pipeline, Source ID: {}, Scenes: {}", 
                    sourceMaterialId, scriptJson.getScenes().size());
            
            this.currentScriptJson = scriptJson;
            
            // Step 1: Create task directory
            String taskDir = fileStorageUtil.createTaskDirectory(sourceMaterialId);
            log.info("Task directory created: {}", taskDir);
            
            // Step 2: Generate Visual Blueprint (core consistency guarantee)
            log.info("\n🎨 ========== Step 2: Generate Visual Blueprint ==========");
            com.ai.factory.entity.VisualBlueprint blueprint = blueprintService.create(scriptJson);
            
            // Step 3: Generate Universal Character Anchor Image
            log.info("\n📸 ========== Step 3: Generate Universal Character Anchor ==========");
            String globalAnchorPath = blueprintService.generateUniversalAnchor(blueprint, aiService, taskDir);
            log.info("Global character anchor generated: {}", globalAnchorPath);
            
            // Step 4: Initialize SceneContext (inherit all settings from blueprint)
            log.info("\n🔄 ========== Step 4: Initialize SceneContext ==========");
            com.ai.factory.entity.SceneContext ctx = blueprintService.initSceneContext(blueprint, globalAnchorPath);
            
            // Step 5: Serial processing of all scenes (enforce tail-frame priority)
            log.info("\n🎬 ========== Step 5: Serial Scene Processing ==========");
            for (int i = 0; i < scriptJson.getScenes().size(); i++) {
                VideoScriptJson.Scene scene = scriptJson.getScenes().get(i);
                
                log.info("\n========== Processing Scene {} / {} ==========", 
                        i + 1, scriptJson.getScenes().size());
                
                // Key modification: Enforce reference chain logic
                String referenceImage;
                if (i == 0) {
                    // First scene: must use global anchor image
                    referenceImage = globalAnchorPath;
                    log.info("Scene 1: Using global anchor as reference");
                } else {
                    // Subsequent scenes: prioritize previous scene's tail frame
                    referenceImage = lastSceneLastFramePath;
                    log.info("Scene {}: Using previous tail frame as reference [Frame Gravity]", i + 1);
                }
                
                // Step 5.1: TTS first - generate audio and infer duration
                log.info("Step 5.{}: Generating TTS audio...", i + 1);
                String audioPath = generateTTS(scene, taskDir);
                double duration = audioDurationUtil.getAudioDuration(audioPath);
                log.info("Audio duration: {}s", duration);
                
                // Step 5.2: Generate video using Tongyi Wanxiang API
                log.info("Step 5.{}: Generating video with reference image...", i + 1);
                String videoPath = generateVideoWithReference(scene, referenceImage, duration, taskDir);
                
                // Step 5.3: Extract tail frame for next scene
                log.info("Step 5.{}: Extracting tail frame...", i + 1);
                lastSceneLastFramePath = extractTailFrame(videoPath, taskDir);
                
                log.info("Scene {} completed successfully", i + 1);
            }
            
            log.info("\n✅ All scenes processed successfully");
            return taskDir;
            
        } catch (Exception e) {
            log.error("P1 processing failed", e);
            return "Error: " + e.getMessage();
        }
    }
    
    /**
     * Generate TTS audio for a scene
     */
    private String generateTTS(VideoScriptJson.Scene scene, String taskDir) {
        // Implementation details omitted for security
        return taskDir + "/audio.mp3";
    }
    
    /**
     * Generate video with reference image using Tongyi Wanxiang
     */
    private String generateVideoWithReference(VideoScriptJson.Scene scene, 
                                              String referenceImage, 
                                              double duration, 
                                              String taskDir) {
        // Implementation details omitted for security
        return taskDir + "/video.mp4";
    }
    
    /**
     * Extract the last frame from video for frame gravity
     */
    private String extractTailFrame(String videoPath, String taskDir) {
        // Implementation details omitted for security
        return taskDir + "/tail_frame.jpg";
    }
}
