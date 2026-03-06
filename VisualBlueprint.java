package com.ai.factory.entity;

import lombok.Data;
import lombok.extern.slf4j.Slf4j;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

/**
 * Visual Blueprint - Core Carrier for Global Consistency
 * 
 * Design Philosophy:
 * 1. Character DNA Locking - Extract key features and auto-expand into "uniqueness description"
 * 2. Environment Landmark Locking - Generate 3 non-interfering background anchors to prevent drift
 * 
 * This blueprint is generated at task start and贯穿 all scenes to ensure visual consistency
 */
@Slf4j
@Data
public class VisualBlueprint {
    
    /**
     * Character DNA - Uniqueness feature description
     * Contains: Base description + auto-expanded detail features
     */
    private String characterDNA;
    
    /**
     * Environment Landmarks List - 3 fixed background anchors
     * Example: ["bookshelf on the LEFT", "desk lamp on the RIGHT", "framed picture on the BACK wall"]
     */
    private List<String> environmentLandmarks;
    
    /**
     * Camera Setup - Unified cinematography parameters
     */
    private String cameraSetup;
    
    /**
     * Lighting Setup - Unified lighting effects
     */
    private String lightingSetup;
    
    /**
     * Color Grading - Unified color style
     */
    private String colorGrading;
    
    // ========================================
    // Static Constant Pool - For auto-generation
    // P0 Enhancement: From "random generation" to "forced constant locking"
    // ========================================
    
    // P0.1 Forced Spatial Coordinate System Constants (all scenes share same coordinates)
    private static final String SPATIAL_LAYOUT_TEMPLATE = 
        "STRICT_LAYOUT: [Main_Subject] at center (x=0.5, y=0.6, z=0.5). " +
        "[Landmark_Left]: vertical object at x=0.1-0.3 (left third of frame). " +
        "[Landmark_Right]: warm light source at x=0.7-0.9 (right third of frame). " +
        "[Landmark_Back]: plain wall or shallow depth element at z=1.0 (background plane). " +
        "Camera distance: z=0.0 (lens position). Subject-to-camera: 0.5 units. " +
        "Depth of field: f/2.8 equivalent, subject in sharp focus, background slightly soft.";
    
    // P0.2 Forced Lighting Parameter Constants (Three-Point Lighting)
    private static final String LIGHTING_PARAMETERS = 
        "THREE_POINT_LIGHTING_SETUP: " +
        "Key_Light: 45° front-left, intensity=0.8, color_temp=3200K (warm white). " +
        "Fill_Light: 45° front-right, intensity=0.4, color_temp=3200K (soft shadow reduction). " +
        "Back_Light: behind subject, intensity=0.6, color_temp=4500K (rim lighting for hair separation). " +
        "Ambient: global illumination, bounce light from ceiling, intensity=0.2.";
    
    // P0.3 Forced Color Grading Constants (Cinematic Color Correction)
    private static final String COLOR_GRADING_CONSTANTS = 
        "COLOR_SCHEME: Warm golden_hour_tones. " +
        "Highlights: slight orange cast (RGB: 255,245,230). " +
        "Shadows: subtle teal contrast (RGB: 40,50,60). " +
        "Midtones: neutral skin tone preservation. " +
        "Saturation: -10% (low saturation for cinematic look). " +
        "Contrast: +15% (moderate contrast for depth).";
    
    // P0.4 Forced Camera Parameter Constants (Fixed Position)
    private static final String CAMERA_PARAMETERS = 
        "CAMERA_LOCK: Tripod-mounted, zero movement. " +
        "Focal_length: 35mm full-frame equivalent. " +
        "Aperture: f/2.8 (medium close-up isolation). " +
        "ISO: 400 (indoor lighting). " +
        "Shutter_speed: 1/50s (natural motion blur). " +
        "White_balance: 3200K (tungsten). " +
        "Composition: Centered subject, eye-level angle, rule-of-thirds grid aligned.";
    
    private static final String[] LEFT_LANDMARKS = {
        "tall bookshelf filled with books",
        "floor lamp with warm bulb",
        "coat rack with hanging jacket",
        "small plant in white pot",
        "wooden cabinet with drawers"
    };
    
    private static final String[] RIGHT_LANDMARKS = {
        "desk lamp casting warm glow",
        "computer monitor with dark screen",
        "coffee mug on small table",
        "wall clock showing 3 PM",
        "bluetooth speaker on shelf"
    };
    
    private static final String[] BACK_LANDMARKS = {
        "plain wall with subtle texture",
        "large abstract painting",
        "whiteboard with faint markings",
        "curtain with vertical folds",
        "textured wallpaper pattern"
    };
    
    /**
     * Factory method to generate complete visual blueprint from script
     * 
     * @param scriptJson Video script JSON
     * @return Complete visual blueprint object
     */
    public static VisualBlueprint createFromScript(Object scriptJson) {
        VisualBlueprint blueprint = new VisualBlueprint();
        
        // 1. Generate character DNA (with auto-expanded details)
        blueprint.setCharacterDNA(generateCharacterDNA(scriptJson));
        
        // 2. Generate environment landmarks (3 non-interfering anchors)
        blueprint.setEnvironmentLandmarks(generateEnvironmentLandmarks());
        
        log.info("🎨 Visual Blueprint Generated:");
        log.info("   - Character DNA: {} characters", blueprint.getCharacterDNA().length());
        log.info("   - Environment Landmarks: {} anchors", blueprint.getEnvironmentLandmarks().size());
        
        return blueprint;
    }
    
    private static String generateCharacterDNA(Object scriptJson) {
        StringBuilder dnaBuilder = new StringBuilder();
        
        // VISUAL_FEATURE_HASH_TABLE: Lock immutable character features
        dnaBuilder.append("VISUAL_FEATURE_HASH_TABLE: {\n");
        dnaBuilder.append("  face_id: FIXED_FROM_REFERENCE,\n");
        dnaBuilder.append("  hairstyle_hash: LOCKED_PATTERN,\n");
        dnaBuilder.append("  outfit_pattern: IMMUTABLE_DESCRIPTOR,\n");
        dnaBuilder.append("  accessory_signature: CONSISTENT_DETAILS\n");
        dnaBuilder.append("}\n");
        
        dnaBuilder.append("\nCHARACTER_DNA_CONSTANT: ");
        dnaBuilder.append("Young Asian male, ~25 years old, clean-shaven, short neat black hair. ");
        dnaBuilder.append("Wearing grey button-down shirt with visible pocket on left chest. ");
        dnaBuilder.append("Black-rimmed glasses, exact same rectangular shape as reference image. ");
        dnaBuilder.append("Silver watch on left wrist, visible in medium close-up.");
        
        return dnaBuilder.toString();
    }
    
    private static List<String> generateEnvironmentLandmarks() {
        Random random = new Random();
        List<String> landmarks = new ArrayList<>();
        
        // Select one from each category (left, right, back)
        landmarks.add(LEFT_LANDMARKS[random.nextInt(LEFT_LANDMARKS.length)]);
        landmarks.add(RIGHT_LANDMARKS[random.nextInt(RIGHT_LANDMARKS.length)]);
        landmarks.add(BACK_LANDMARKS[random.nextInt(BACK_LANDMARKS.length)]);
        
        return landmarks;
    }
}
