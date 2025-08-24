MSG="IM_AWAKE"

RESPONSE=$(docker run --rm --network=tp0_testing_net alpine sh -c "echo '$MSG' | nc server 12345")

if [ "$RESPONSE" = "$MSG" ]; then
    echo "action: test_echo_server | result: success"
    exit 0
else
    echo "action: test_echo_server | result: fail"
    exit 1
fi