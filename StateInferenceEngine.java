package com.ai.factory.utils;

import lombok.extern.slf4j.Slf4j;

/**
 * State Inference Engine - P1 Priority Enhancement
 * 
 * Core Function: Automatically infer the starting state (INITIAL_STATE) of the current scene 
 * based on the action from the previous scene.
 * 
 * Design Philosophy:
 * 1. Distinguish between "Starting Pose (Static)" and "Target Motion (Dynamic)"
 * 2. Prevent AI from re-executing previous actions before transitioning
 * 3. Enforce direct start from the ending pose of the previous action
 */
@Slf4j
public class StateInferenceEngine {
    
    /**
     * Infer the starting state based on previous action
     * 
     * @param prevActionSummary Action description from previous scene
     * @return Starting state description for current scene
     */
    public static String inferInitialState(String prevActionSummary) {
        if (prevActionSummary == null || prevActionSummary.trim().isEmpty()) {
            return "neutral standing posture, hands at sides";
        }
        
        String action = prevActionSummary.toLowerCase();
        
        // Rule 1: If previous was "wave/raise hands" → Current start: hands high
        if (action.matches(".*(wave|waving|hands.*high|hands.*above|arms.*up).*")) {
            log.debug("State inference: previous wave → current start: hands high above head");
            return "hands HIGH ABOVE HEAD (ending position of previous wave), arms extended upward ~160 degrees";
        }
        
        // Rule 2: If previous was "lower hands" → Current start: hands at chest level
        if (action.matches(".*(lower|lowering|drop|dropping|hands.*down).*")) {
            log.debug("State inference: previous lower hands → current start: hands at chest level");
            return "hands at CHEST LEVEL (mid-point of lowering motion), elbows bent ~90 degrees";
        }
        
        // Rule 3: If previous was "lean forward" → Current start: body leaning
        if (action.matches(".*(lean|leaning|forward|bend).*")) {
            log.debug("State inference: previous lean → current start: maintaining lean");
            return "body LEANING FORWARD ~15 degrees from vertical, shoulders ahead of hips";
        }
        
        // Rule 4: If previous was "reach/grab" → Current start: arm extended
        if (action.matches(".*(reach|reaching|pick|grab|take).*")) {
            log.debug("State inference: previous reach → current start: arm extended");
            return "arm EXTENDED FORWARD toward object, fingers slightly curled for grasping";
        }
        
        // Rule 5: If previous was "turn" → Current start: body rotated
        if (action.matches(".*(turn|turning|rotate|pivot).*")) {
            log.debug("State inference: previous turn → current start: body rotated");
            return "body ROTATED ~45 degrees from center, facing new direction";
        }
        
        // Default: Neutral starting state
        log.debug("State inference: no specific rule matched → using neutral state");
        return "neutral posture, relaxed stance, hands at natural sides";
    }
    
    /**
     * Build complete motion directive with state awareness
     * 
     * @param currentAction Target action for current scene
     * @param prevActionSummary Action summary from previous scene
     * @return Complete state-aware motion directive
     */
    public static String buildStateAwareMotion(String currentAction, String prevActionSummary) {
        String initialState = inferInitialState(prevActionSummary);
        
        // P1 Enhancement: Direct transition without posture reset
        return String.format(
            "INITIAL_STATE: %s. " +
            "MOTION_TARGET: %s. " +
            "TRANSITION_RULE: Move DIRECTLY from INITIAL_STATE to MOTION_TARGET without resetting posture. " +
            "NO intermediate poses, NO re-imagining of starting position. " +
            "Continuous fluid motion from the exact frozen pose of the reference image.",
            initialState,
            currentAction
        );
    }
}
